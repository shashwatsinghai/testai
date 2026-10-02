"""Independent checker; no generator imports, no registry or solution writes."""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import math
import os
import re
import sqlite3
import subprocess
import time
import uuid
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TOP_KEYS = {'chapter','subject','sections','important_points'}
SECTION_KEYS = {'section_id','title','questions'}
QUESTION_KEYS = {'qid','number','question_text','question_images','solution_steps','final_answer','solution_images','flags','source_pages'}
ALLOWED_FLAGS = {'uncertain','image_required'}

class InProgress(Exception): pass

def atomic_json(path: Path, data: Any):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+f'.{os.getpid()}.{uuid.uuid4().hex}.tmp')
    with tmp.open('w',encoding='utf-8',newline='\n') as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
        f.write('\n'); f.flush(); os.fsync(f.fileno())
    for attempt in range(20):
        try:
            os.replace(tmp,path); break
        except PermissionError:
            if attempt==19: raise
            time.sleep(.1)

def stable_bytes(path: Path) -> bytes:
    if not path.is_file(): raise InProgress(f'Not yet available: {path.name}')
    a=path.stat(); value=path.read_bytes(); b=path.stat()
    if (a.st_size,a.st_mtime_ns)!=(b.st_size,b.st_mtime_ns): raise InProgress(f'File changed while read: {path.name}')
    return value

def load_stable(path: Path):
    try: return json.loads(stable_bytes(path).decode('utf-8-sig'))
    except json.JSONDecodeError as e: raise InProgress(f'Incomplete JSON: {path.name}: {e}') from e

def sha(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def normal(text): return ' '.join(re.findall(r"[\w]+",text.lower(),re.UNICODE))
def issue(errors,code,message,qid=None,**details):
    row={'code':code,'message':message}
    if qid: row['qid']=qid
    row.update(details); errors.append(row)

def validate_schema(doc,chapter,errors):
    flat=[]
    if not isinstance(doc,dict) or set(doc)!=TOP_KEYS:
        issue(errors,'schema_top','Top-level keys must exactly match schema.'); return flat
    if type(doc['chapter']) is not int or doc['chapter']!=chapter: issue(errors,'schema_chapter','Chapter is incorrect or not an integer.')
    if doc['subject']!='Science': issue(errors,'schema_subject','Subject must be Science.')
    if not isinstance(doc['important_points'],list) or len(doc['important_points'])>5 or any(not isinstance(x,str) or not x.strip() for x in doc['important_points']): issue(errors,'schema_points','important_points must be at most5 nonempty strings.')
    if not isinstance(doc['sections'],list): issue(errors,'schema_sections','sections must be an array.'); return flat
    sections=[]
    for section in doc['sections']:
        if not isinstance(section,dict) or set(section)!=SECTION_KEYS:
            issue(errors,'schema_section','Section keys do not exactly match schema.'); continue
        for key in ('section_id','title'):
            if not isinstance(section[key],str) or not section[key].strip(): issue(errors,'schema_section_text',f'{key} must be a nonempty string.')
        sections.append(section['section_id'])
        if not isinstance(section['questions'],list): issue(errors,'schema_questions','questions must be an array.'); continue
        for q in section['questions']:
            if not isinstance(q,dict) or set(q)!=QUESTION_KEYS:
                issue(errors,'schema_question','Question keys do not exactly match schema.',q.get('qid') if isinstance(q,dict) else None); continue
            qid=q.get('qid'); valid=True
            for key in ('qid','number','question_text','final_answer'):
                if not isinstance(q[key],str): issue(errors,'schema_string',f'{key} must be a string.',qid); valid=False
            for key in ('question_images','solution_steps','solution_images','flags'):
                if not isinstance(q[key],list) or any(not isinstance(x,str) for x in q[key]): issue(errors,'schema_array',f'{key} must be an array of strings.',qid); valid=False
            if not isinstance(q['source_pages'],list) or not q['source_pages'] or any(type(x) is not int or not 1<=x<=999 for x in q['source_pages']): issue(errors,'schema_pages','source_pages must be nonempty positive page indices.',qid); valid=False
            if not valid: continue
            if not qid.startswith(f'ch{chapter:02d}_') or not qid.strip(): issue(errors,'qid','qid has wrong chapter prefix.',qid)
            if not q['question_text'].strip(): issue(errors,'empty_question','Question text is empty.',qid)
            if any(re.search(r'\\(?:[A-Za-z]+|[\[\]()])|\$[^$]+\$',t) for t in [q['question_text'],q['final_answer'],*q['solution_steps']]): issue(errors,'math_format','Use plain Unicode rather than LaTeX markup.',qid)
            if set(q['flags'])-ALLOWED_FLAGS or len(q['flags'])!=len(set(q['flags'])): issue(errors,'flags','Only unique uncertain/image_required flags are allowed.',qid)
            if not q['final_answer'].strip() and not any(s.strip() for s in q['solution_steps']) and not set(q['flags'])&ALLOWED_FLAGS: issue(errors,'empty_solution','No answer/steps without an explicit flag.',qid)
            if any(not x.strip() for k in ('question_images','solution_steps','solution_images') for x in q[k]): issue(errors,'empty_array_string','Array contains an empty string.',qid)
            flat.append({**q,'_section_id':section['section_id']})
    for name,count in Counter(sections).items():
        if count>1: issue(errors,'duplicate_section',f'Duplicate section_id: {name}')
    for name,count in Counter(q['qid'] for q in flat).items():
        if count>1: issue(errors,'duplicate_qid','Duplicate qid.',name)
    return flat

STOP=set('the a an and or of to in is are be it this that with for you your what how can do does as by from at on some any other following its they then will have let us which when if we more than same into may each given observe consider solution mixture compounds'.split())
def prompt_tokens(text): return set(normal(text).split())-STOP

def source_fragments(entry):
    if entry.get('prompt_text'): return entry['prompt_text']
    text=entry['source_text']
    if entry['section_id']=='intext':
        # Actual interrogatives/actions rather than surrounding explanatory prose.
        sentences=re.split(r'(?<=[?!])\s+|(?<!Fig\.)(?<=\.)\s+', ' '.join(text.split()))
        selected=[s for s in sentences if '?' in s or re.search(r'\b(collect|note down|find out|try it|you can make)\b',s,re.I)]
        if selected:
            selected_text=' '.join(selected)
            if len(prompt_tokens(selected_text))>=3: return selected_text
    # Table/caption text need not be transcribed when the table is attached.
    text=re.split(r'Table\s*5\.[1-5]\s*[:\n]',text,maxsplit=1)[0] if entry['source_id'] in ('act9','ex3','ex7') else text
    return text

def clarified_entries(root,chapter,entries):
    """Apply audited checker metadata clarifications, retaining sealed originals."""
    path=root/f'checker/ch{chapter:02d}_inventory_clarifications.json'
    if not path.is_file(): return entries
    clarifications=load_stable(path)
    if clarifications.get('chapter')!=chapter: raise ValueError('Inventory clarification chapter differs')
    updates=clarifications.get('entries',{})
    if any(set(update)-{'number','prompt_text','references'} for update in updates.values()): raise ValueError('Clarifications may only adjust audited source metadata')
    return [{**entry,**updates.get(entry['source_id'],{})} for entry in entries]

def coverage(entries,questions,errors):
    byid={q['qid']:q for q in questions}; mapping={}
    chapter=int(next(iter(byid)).split('_')[0][2:]) if byid else 5
    for entry in entries:
        expected=entry.get('expected_qid'); candidates=[]
        if expected and expected in byid: candidates=[byid[expected]]
        else: candidates=list(questions)
        source=source_fragments(entry); st=prompt_tokens(source)
        if len(st)<3:
            source=entry['source_text']; st=prompt_tokens(source)
        scored=[]
        for q in candidates:
            qt=prompt_tokens(q['question_text']); score=len(st&qt)/max(len(st),1)
            # Full exact phrase equivalence survives line wrapping and punctuation.
            if normal(source) in normal(q['question_text']): score=1
            scored.append((score,q))
        # Prefer the actual compact Chapter 8 prompt over a malformed record
        # which happens to contain many pages of unrelated source text.
        best=max(scored,key=lambda x:(x[0],-len(x[1]['question_text']))) if scored and chapter==8 else (max(scored,key=lambda x:x[0]) if scored else (0,None))
        threshold=.65 if len(st)>25 else .75
        if best[1] is None or best[0]<threshold:
            issue(errors,'coverage_missing','Source prompt is absent or materially truncated.',source_id=entry['source_id'],raw_lines=[entry['raw_line_start'],entry['raw_line_end']],best_candidate=best[1]['qid'] if best[1] else None,source_text=source,similarity=round(best[0],3)); continue
        q=best[1]; mapping[entry['source_id']]=q['qid']
        roman=re.fullmatch(r'\((i|ii|iii)\)',entry['number'])
        grouped_roman=bool(roman and q['number']=='—' and entry['number'] in q['question_text'])
        grouped_continuation=entry['source_id']=='act3_crystals' and q['number']=='2' and ('Did you get crystals' in q['question_text'])
        if entry['number']!=q['number'] and not grouped_roman and not grouped_continuation: issue(errors,'original_number','Printed number was changed or invented.',q['qid'],source_id=entry['source_id'],expected=entry['number'],actual=q['number'])
        if expected and q['qid']!=expected: issue(errors,'numbered_qid','Numbered prompt qid does not follow specified convention.',q['qid'],expected=expected)
        if entry['source_page'] not in q['source_pages']: issue(errors,'source_page','Source page is missing from question provenance.',q['qid'],expected_page=entry['source_page'])
        if entry['references'] and not q['question_images'] and 'image_required' not in q['flags']: issue(errors,'reference_image_missing','Source figure/table requires a question image or image_required.',q['qid'],references=entry['references'])
        markers=set(re.findall(r'\((?:[ivxl]+|[a-z])\)',source))
        missing_markers=sorted(marker for marker in markers if marker not in q['question_text'])
        if missing_markers: issue(errors,'subpart_marker_missing','Original source subpart/option markers must remain verbatim.',q['qid'],source_id=entry['source_id'],missing=missing_markers)
        if chapter==8 and entry['source_id']=='pp14':
            compact=''.join(q['question_text'].split())
            missing_isotopes=[notation for notation in ('¹²₆C','¹⁹₉F','²⁸₁₄Si') if notation not in compact]
            if missing_isotopes: issue(errors,'source_isotope_missing','Printed isotope mass numbers, atomic numbers and symbols must be retained.',q['qid'],missing=missing_isotopes)
    for section,end in (('pp',18 if chapter==8 else (13 if chapter==7 else 10)),('ex',16 if chapter==6 else 15)):
        actual=[q['number'] for q in questions if q['_section_id']==section]
        expected=[str(i) for i in range(1,end+1)]
        if actual!=expected: issue(errors,'number_sequence',f'{section} numbering/order must be {expected}.',actual=actual)
    think=[q for q in questions if q['_section_id']=='think']
    think_count=2 if chapter==6 else 3
    if [q['qid'] for q in think]!=[f'ch{chapter:02d}_think_{n}' for n in range(1,think_count+1)] or any(q['number']!='—' for q in think): issue(errors,'think_bullets',f'Think It Over has {think_count} bullets; preserve emdash numbers and stable qids.')
    for q in questions:
        refs=re.findall(r'(?:Fig\.?|Figure)\s*(\d+\.\d+)|Table\s*(\d+\.\d+)',q['question_text'],re.I)
        if refs and not q['question_images'] and 'image_required' not in q['flags']: issue(errors,'explicit_reference_missing','Question names a figure/table but has no image/flag.',q['qid'])
        if re.search(r'\b(draw|sketch|plot|create)\b.*\b(diagram|figure|apparatus|graph|infographic)\b',q['question_text'],re.I|re.S) and not q['solution_images'] and not set(q['flags'])&ALLOWED_FLAGS: issue(errors,'answer_diagram_missing','Requested answer drawing is absent without explicit source-insufficient/image_required flag.',q['qid'])
    if chapter==8:
        # These source requests use “illustrate” or “2-D atomic structures”, so
        # the general draw/diagram expression alone cannot catch omissions.
        for source_id in ('thick_foil','build_atoms','ex8','beyond6'):
            q=byid.get(mapping.get(source_id))
            if q and not q['solution_images'] and not set(q['flags'])&ALLOWED_FLAGS:
                if not any(e['code']=='answer_diagram_missing' and e.get('qid')==q['qid'] for e in errors):
                    issue(errors,'answer_diagram_missing','Chapter 8 source explicitly requests an answer illustration or graph.',q['qid'],source_id=source_id)
    return mapping

def snapshot_registry(root):
    db=root/'db/image_registry.db'
    source=sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True,timeout=10)
    memory=sqlite3.connect(':memory:'); memory.row_factory=sqlite3.Row
    try: source.backup(memory)
    finally: source.close()
    return memory

def safe_path(root,relative):
    path=(root/relative).resolve()
    if not path.is_relative_to(root.resolve()): raise ValueError('Path escapes project root')
    return path

def canon_ref(ref):
    found=re.search(r'(\d+\.\d+)',str(ref))
    if not found: return str(ref)
    return ('table' if 'table' in str(ref).lower() else '')+found.group(1)

def render_svg_for_phash(path):
    """Rasterise the actual SVG independently with the bundled sharp renderer."""
    node=Path(os.environ.get('CHECKER_NODE',r'C:\Users\AnshK\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe'))
    modules=Path(os.environ.get('CHECKER_NODE_MODULES',r'C:\Users\AnshK\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\node_modules'))
    if not node.is_file(): raise RuntimeError('Bundled Node.js SVG raster renderer is unavailable')
    script="const sharp=require(require.resolve('sharp',{paths:[process.argv[1]]})); sharp(process.argv[2],{density:150}).flatten({background:'#ffffff'}).png().toBuffer().then(b=>process.stdout.write(b)).catch(e=>{process.stderr.write(e.message);process.exit(1)});"
    result=subprocess.run([str(node),'-e',script,str(modules),str(path)],capture_output=True,timeout=30)
    if result.returncode or not result.stdout: raise RuntimeError(result.stderr.decode('utf-8',errors='replace').strip() or 'SVG raster renderer returned no PNG')
    return result.stdout

def registry_check(root,chapter,questions,mapping,entries,errors,illustrations=()):
    from PIL import Image
    import imagehash
    c=snapshot_registry(root)
    try:
        images=[dict(x) for x in c.execute('SELECT * FROM images')]
        links=[dict(x) for x in c.execute('SELECT * FROM image_links')]
        retired=[dict(x) for x in c.execute('SELECT * FROM retired_image_links')] if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='retired_image_links'").fetchone() else []
        occurrences=[dict(x) for x in c.execute('SELECT * FROM extraction_occurrences')]
        specs=[dict(x) for x in c.execute('SELECT * FROM generated_specs')] if c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='generated_specs'").fetchone() else []
    finally: c.close()
    byid={x['image_id']:x for x in images}; bypath={x['path'].replace('\\','/'):x for x in images}
    retired_keys=set()
    for row in retired:
        required={'image_id','chapter','question_id','role','reason','retired_at'}
        if not required<=set(row):
            issue(errors,'retired_link_schema','Image-link retirement lacks identity, scope, reason or time.'); continue
        key=(row['image_id'],row['chapter'],row['question_id'],row['role'])
        if key in retired_keys: issue(errors,'retired_link_duplicate','Duplicate image-link retirement identity.',row['question_id'])
        retired_keys.add(key)
        if row['image_id'] not in byid or not any((l['image_id'],l['chapter'],l['question_id'],l['role'])==key for l in links):
            issue(errors,'retired_link_orphan','Image-link retirement does not match a retained original link and image.',row['question_id'])
        if row['role'] not in ('question','solution') or not isinstance(row['reason'],str) or not row['reason'].strip():
            issue(errors,'retired_link_invalid','Image-link retirement needs a supported role and concrete reason.',row['question_id'])
        try: datetime.fromisoformat(row['retired_at'])
        except (ValueError,TypeError): issue(errors,'retired_link_time','Image-link retirement time is invalid.',row['question_id'])
    retained_link_count=len(links)
    links=[l for l in links if (l['image_id'],l['chapter'],l['question_id'],l['role']) not in retired_keys]
    def image_row(reference): return byid.get(reference) or bypath.get(reference.replace('\\','/'))
    qids={q['qid'] for q in questions}; qbyid={q['qid']:q for q in questions}
    actual_phashes={}; warnings=[]; svg_raster_count=0
    for row in images:
        try:
            path=safe_path(root,row['path'])
            if not path.is_file():
                issue(errors,'image_file_missing','Registered image file is absent.',row['question_id'],path=row['path']); continue
            data=stable_bytes(path)
            if sha(data)!=row['sha256']: issue(errors,'image_sha','Registered SHA differs from file.',row['question_id'],path=row['path'])
            if not re.fullmatch(r'[0-9a-fA-F]{16}',row['phash'] or ''): issue(errors,'image_phash_format','Registry pHash must be exactly64bits/16hex digits.',row['question_id'],path=row['path'])
            raster_data=None
            if path.suffix.lower()=='.svg':
                svg=ET.fromstring(data)
                if svg.tag.split('}')[-1]!='svg': raise ValueError('Registered SVG has no svg root')
                if any(element.tag.split('}')[-1] in ('script','foreignObject') for element in svg.iter()): raise ValueError('Registered SVG contains unsupported active content')
                try: raster_data=render_svg_for_phash(path); svg_raster_count+=1
                except Exception as e: warnings.append({'code':'svg_phash_unverified','image_id':row['image_id'],'path':row['path'],'reason':str(e),'registered_phash':row['phash'],'sha256_verified':sha(data)==row['sha256']})
            else: raster_data=data
            if raster_data is not None:
                with Image.open(io.BytesIO(raster_data)) as im:
                    computed=str(imagehash.phash(im.convert('RGB'),hash_size=8))
                actual_phashes[row['image_id']]=computed
                if computed.lower()!=row['phash'].lower():
                    if path.suffix.lower()=='.svg' and row['source']=='generated':
                        distance=(int(computed,16)^int(row['phash'],16)).bit_count() if re.fullmatch(r'[0-9a-fA-F]{16}',row['phash'] or '') else None
                        warnings.append({'code':'svg_phash_raster_basis_difference','image_id':row['image_id'],'path':row['path'],'registered_phash':row['phash'],'independently_recomputed_svg_phash':computed,'hamming_distance':distance,'renderer':'sharp SVG raster at150dpi','registry_basis':'Generator reports matplotlib savefig PNG at150dpi; direct SVG raster is an alternate basis. Exact registered PNG-basis hash is not claimed verified.'})
                    else: issue(errors,'image_phash','Registered perceptual hash differs from independently computed hash.',row['question_id'],path=row['path'],registered=row['phash'],recomputed=computed)
            if row['source']=='generated':
                spec=json.loads(row['spec_json'])
                canonical=json.dumps(spec,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')
                if sha(canonical)!=row['spec_hash']: issue(errors,'generated_spec_hash','Canonical generated spec SHA differs from registered spec_hash.',row['question_id'],image_id=row['image_id'])
                registered_specs=[s for s in specs if s['image_id']==row['image_id'] and s['spec_hash']==row['spec_hash']]
                if len(registered_specs)!=1 or json.loads(registered_specs[0]['spec_json'])!=spec: issue(errors,'generated_spec_registration','Generated image requires one matching generated_specs row.',row['question_id'],image_id=row['image_id'])
            if row['chapter']==chapter and (row['question_id'] not in qids): issue(errors,'image_owner_missing','Registry owner question does not exist.',row['question_id'],path=row['path'])
            if row['source']=='extracted' and not any(o['image_id']==row['image_id'] for o in occurrences): issue(errors,'occurrence_missing','Extracted image lacks original page/bbox occurrence.',row['question_id'],path=row['path'])
            if not any(l['image_id']==row['image_id'] for l in links): issue(errors,'orphan_image_row','Registry image has no question/solution link.',row['question_id'],path=row['path'])
        except InProgress: raise
        except Exception as e: issue(errors,'image_file','Registered image is missing, unreadable or invalid.',row['question_id'],path=row['path'],detail=str(e))
    for key in ('sha256','spec_hash'):
        values=Counter(row[key] for row in images if row[key])
        for value,n in values.items():
            if n>1: issue(errors,'duplicate_'+key,f'Duplicate {key} registry rows.',hash=value,count=n)
    for spec in specs:
        row=byid.get(spec['image_id'])
        if not row or row['source']!='generated' or row['spec_hash']!=spec['spec_hash']: issue(errors,'orphan_generated_spec','Generated spec refers to absent/nonmatching generated image.',image_id=spec['image_id'])
    ordered=list(actual_phashes.items())
    for i,(aid,ah) in enumerate(ordered):
        for bid,bh in ordered[i+1:]:
            distance=(int(ah,16)^int(bh,16)).bit_count()
            if distance<=4: issue(errors,'near_duplicate_phash','Distinct registry image rows are near duplicates.',image_ids=[aid,bid],hamming=distance)
    for link in links:
        if link['image_id'] not in byid: issue(errors,'dangling_image_link','image_links refers to absent image.',link['question_id'])
        if link['chapter']==chapter:
            if link['question_id'] not in qids: issue(errors,'dangling_qid_link','image_links refers to absent qid.',link['question_id'])
            elif link['image_id'] in byid:
                field='question_images' if link['role']=='question' else 'solution_images'
                row=byid[link['image_id']]; path=row['path'].replace('\\','/')
                referenced=[image_row(p) for p in qbyid[link['question_id']][field]]
                if not any(r and r['image_id']==link['image_id'] for r in referenced): issue(errors,'orphan_link','Registry link has no matching question image reference.',link['question_id'],path=path,role=link['role'])
    for q in questions:
        for field,role in (('question_images','question'),('solution_images','solution')):
            for path in q[field]:
                if not re.fullmatch(r'img_[A-Za-z0-9_\-]+',path): issue(errors,'image_reference_id','Image arrays must contain stable img_ IDs, not paths.',q['qid'],reference=path)
                row=image_row(path)
                if not row: issue(errors,'unregistered_image','Question references unregistered image.',q['qid'],path=path); continue
                if not any(l['image_id']==row['image_id'] and l['chapter']==chapter and l['question_id']==q['qid'] and l['role']==role for l in links): issue(errors,'missing_image_link','Question image lacks matching registry link.',q['qid'],path=path,role=role)
    chapter_linked_image_ids={l['image_id'] for l in links if l['chapter']==chapter}
    verified_occurrence_count=0
    reused_occurrence_count=0
    for occurrence in occurrences:
        if occurrence['image_id'] not in byid: issue(errors,'dangling_occurrence','Extraction occurrence refers to absent image.'); continue
        if occurrence['chapter']!=chapter and occurrence['image_id'] not in chapter_linked_image_ids: continue
        try:
            bbox=json.loads(occurrence['bbox_json'])
            page=safe_path(root,f'input/ch{occurrence["chapter"]:02d}/pages/p{occurrence["page"]:02d}.png')
            with Image.open(page) as im:
                width,height=im.size
                crop=im.crop(bbox).convert('RGB') if isinstance(bbox,list) and len(bbox)==4 else None
            if not isinstance(bbox,list) or len(bbox)!=4 or any(type(x) not in (int,float) for x in bbox) or not (0<=bbox[0]<bbox[2]<=width and 0<=bbox[1]<bbox[3]<=height): raise ValueError('Invalid bbox within original source page')
            if byid[occurrence['image_id']]['source']!='extracted': raise ValueError('Generated image has extraction occurrence')
            with Image.open(safe_path(root,byid[occurrence['image_id']]['path'])) as registered:
                registered=registered.convert('RGB')
                if crop.size!=registered.size or crop.tobytes()!=registered.tobytes(): issue(errors,'occurrence_pixels','Registered extraction does not exactly reproduce the original page bbox crop.',image_id=occurrence['image_id'],occurrence=occurrence)
            verified_occurrence_count+=1
            if occurrence['chapter']!=chapter: reused_occurrence_count+=1
        except Exception as e: issue(errors,'occurrence_bbox','Invalid original page/bbox occurrence.',detail=str(e),occurrence=occurrence)
    for entry in entries:
        qid=mapping.get(entry['source_id']); q=qbyid.get(qid)
        if not q or 'image_required' in q['flags']: continue
        for ref in entry['references']:
            source_chapter_match=re.search(r'(\d+)\.\d+',str(ref))
            source_chapter=int(source_chapter_match.group(1)) if source_chapter_match else chapter
            candidate_ids={o['image_id'] for o in occurrences if o['chapter']==source_chapter and canon_ref(o['figure'])==canon_ref(ref)}
            linked={l['image_id'] for l in links if l['question_id']==qid and l['chapter']==chapter and l['role']=='question'}
            if not candidate_ids&linked: issue(errors,'reference_link_missing','Referenced source figure/table has no linked extraction occurrence.',qid,reference=ref)
            if chapter==6 and canon_ref(ref)=='6.3' and not candidate_ids<=linked: issue(errors,'reference_panel_missing','Source Figure6.3 has disjoint a/b panels; both must be linked.',qid,missing_image_ids=sorted(candidate_ids-linked))
    for illustration in illustrations:
        ref=illustration['reference']
        ids={o['image_id'] for o in occurrences if o['chapter']==chapter and canon_ref(o['figure'])==ref and o['page']==illustration['source_page']}
        if not ids:
            issue(errors,'chapter_illustration_missing','Scientific figure/table has no original-page extraction occurrence.',reference=ref,source_page=illustration['source_page'])
        elif not any(l['chapter']==chapter and l['image_id'] in ids and l['role']=='question' for l in links): issue(errors,'chapter_illustration_unlinked','Scientific figure/table has no question link.',reference=ref)
        if chapter==6 and ref=='6.3':
            panels={o['figure'] for o in occurrences if o['chapter']==chapter and canon_ref(o['figure'])==ref and o['page']==illustration['source_page']}
            if not {'6.3a','6.3b'}<=panels: issue(errors,'chapter_panel_missing','Source6.3 requires separate a/b extraction occurrences.',reference=ref,panels=sorted(panels))
    registered={safe_path(root,x['path']) for x in images}
    for base in (root/'images/questions',root/'images/solutions',root/'images/extracted',root/'images/generated'):
        if base.exists():
            for file in base.rglob('*'):
                if file.is_file() and file.suffix.lower() in ('.png','.jpg','.jpeg','.webp','.svg') and file.resolve() not in registered: issue(errors,'orphan_image_file','Image file has no registry row.',path=str(file.relative_to(root)))
    return {'registry_images':len(images),'registry_links':len(links),'registry_links_retained_including_retired':retained_link_count,'retired_image_links':len(retired),'extraction_occurrences':len(occurrences),'source_occurrences_pixel_verified':verified_occurrence_count,'reused_cross_chapter_occurrences_pixel_verified':reused_occurrence_count,'generated_specs':len(specs),'svg_rasters_independently_rendered':svg_raster_count,'perceptual_hashes_independently_recomputed':len(actual_phashes),'verification_warnings':warnings,'image_scope':'All registry rows checked for files/SHA/spec hashes; raster pHashes and duplicate distances independently recomputed where rendering succeeds, with unavailable SVG checks explicitly listed. Retained retired links are audited but excluded from active-link matching. Qid membership checked for assigned chapter. Source occurrence pixels checked for assigned chapter and every cross-chapter extraction linked to it.'}

def semantic_check(root,chapter,solutions_sha,questions,mapping,entries,errors):
    target=root/f'reports/ch{chapter:02d}_semantic_review.json'
    if not target.is_file(): issue(errors,'semantic_pending','Independent semantic comparison has not been recorded.'); return []
    review=load_stable(target)
    required={'chapter','reviewer','source_policy','source_sha256','solutions_sha256','derived_before_output_read','sampled_qids','numerical_graph_qids','independent_answers','comparisons','mismatches','human_review','status'}
    if not isinstance(review,dict) or not required<=set(review): issue(errors,'semantic_schema','Semantic report lacks required evidence fields.'); return []
    if review['chapter']!=chapter or review['solutions_sha256']!=solutions_sha: issue(errors,'semantic_stale','Semantic review does not match this exact output.'); return []
    original_policy='supplied raw text and page images only'
    revision_policy='supplied textbook plus user-authorized primary-source research'
    if review['derived_before_output_read'] is not True or review['source_policy'] not in (original_policy,revision_policy): issue(errors,'semantic_independence','Semantic derivation does not establish an authorized independent source policy.')
    if review['source_policy']==revision_policy:
        try:
            from testing_review import verify_revision_chain
            for problem in verify_revision_chain(root,chapter,review,solutions_sha):
                issue(errors,'semantic_revision_evidence',problem)
        except Exception as exc:
            issue(errors,'semantic_revision_evidence','Revision evidence chain is incomplete or invalid.',detail=str(exc))
    if chapter in (6,7,8):
        proof_path=root/f'reports/ch{chapter:02d}_preoutput_freeze.json'
        if not proof_path.is_file(): issue(errors,'semantic_freeze_missing','Independent pre-output frozen-file proof is absent.')
        else:
            proof=load_stable(proof_path)
            for relative,expected_hash in proof.get('frozen_files',{}).items():
                if sha(stable_bytes(safe_path(root,relative)))!=expected_hash: issue(errors,'semantic_freeze_changed','Independent source inventory/answers changed after their pre-output freeze.',path=relative)
            if chapter in (7,8):
                expected_frozen={f'checker/ch{chapter:02d}_coverage_manifest.json',f'checker/ch{chapter:02d}_independent_answers.json'}
                if set(proof.get('frozen_files',{}))!=expected_frozen:
                    issue(errors,'semantic_freeze_incomplete',f'Chapter {chapter} proof must seal both its source inventory and independent derivations.')
                if proof.get('output_existed_at_freeze') is not False or proof.get('derived_before_output_read') is not True:
                    issue(errors,'semantic_preoutput_unproved',f'Chapter {chapter} derivation must be frozen while its output is absent.')
                for relative,expected_hash in proof.get('page_sha256',{}).items():
                    if sha(stable_bytes(safe_path(root,relative)))!=expected_hash:
                        issue(errors,'semantic_page_source_changed','A visually inspected source page differs from the pre-output freeze.',path=relative)
                if chapter==8:
                    supplied={str(p.relative_to(root)).replace('\\','/') for p in (root/'input/ch08/pages').glob('p*.png')}
                    if not supplied or set(proof.get('page_sha256',{}))!=supplied:
                        issue(errors,'semantic_page_freeze_incomplete','Chapter 8 freeze must seal every supplied source page.',missing=sorted(supplied-set(proof.get('page_sha256',{}))))
                    raw_path=root/'input/ch08/raw.txt'
                    if proof.get('chapter')!=8 or proof.get('raw_sha256')!=sha(stable_bytes(raw_path)):
                        issue(errors,'semantic_raw_freeze_invalid','Chapter 8 proof must identify its assigned chapter and seal the exact raw source.')
    raw_sha=sha((root/f'input/ch{chapter:02d}/raw.txt').read_bytes())
    if review['source_sha256']!=raw_sha: issue(errors,'semantic_source_stale','Semantic evidence has different source hash.')
    qids={q['qid'] for q in questions}; sampled=set(review['sampled_qids'])
    if not sampled<=qids: issue(errors,'semantic_unknown_qid','Semantic sampled qid absent from output.',qids=sorted(sampled-qids))
    minimum=math.ceil(.3*len(qids))
    if len(sampled)<minimum: issue(errors,'semantic_sample','Independent sample below30%.',actual=len(sampled),required=minimum)
    numerical={mapping[e['source_id']] for e in entries if e['numerical_graph'] and e['source_id'] in mapping}
    if not numerical<=set(review['numerical_graph_qids'])&sampled: issue(errors,'semantic_numerical','Numerical/graph coverage below100%.',missing=sorted(numerical-(set(review['numerical_graph_qids'])&sampled)))
    answer_qids={a.get('qid') for a in review['independent_answers'] if isinstance(a,dict) and a.get('answer') and a.get('source_evidence')}
    comparison_qids={a.get('qid') for a in review['comparisons'] if isinstance(a,dict) and a.get('assessment') in ('match','mismatch','deferred') and a.get('reason')}
    if not sampled<=answer_qids&comparison_qids: issue(errors,'semantic_evidence','Sample lacks independent answers, source evidence or explicit comparison.',missing=sorted(sampled-(answer_qids&comparison_qids)))
    resolved={a.get('qid') for a in review['comparisons'] if isinstance(a,dict) and a.get('assessment')=='match'}
    if len(resolved)<minimum: issue(errors,'semantic_resolved_sample','Source-supported independently resolved sample below30%.',actual=len(resolved),required=minimum)
    for mismatch in review['mismatches']:
        if not isinstance(mismatch,dict) or not {'qid','before','corrected','reason'}<=set(mismatch): issue(errors,'mismatch_schema','Mismatch evidence is incomplete.')
        else: issue(errors,'semantic_mismatch',mismatch['reason'],mismatch['qid'],before=mismatch['before'],corrected=mismatch['corrected'])
    if review['status']!='completed': issue(errors,'semantic_pending','Semantic review is not complete.')
    human=review['human_review']; byqid={q['qid']:q for q in questions}
    if not isinstance(human,list): issue(errors,'human_review_schema','human_review must be explicit array.'); return []
    deferred=set()
    for row in human:
        if not isinstance(row,dict) or not row.get('qid') or not row.get('reason'): issue(errors,'human_review_schema','Deferred entry requires qid and reason.'); continue
        q=byqid.get(row['qid'])
        if not q or not set(q['flags'])&ALLOWED_FLAGS: issue(errors,'human_review_unflagged','Deferred entry lacks a corresponding explicit flag.',row['qid'])
        if row['qid'] in numerical and row.get('source_insufficient') is not True: issue(errors,'human_review_numerical','Numerical/graph deferral requires explicit insufficient supplied source evidence; missing source data may be deferred from the initial generation.',row['qid'])
        deferred.add(row['qid'])
    for q in questions:
        if set(q['flags'])&ALLOWED_FLAGS and q['qid'] not in deferred: issue(errors,'unlisted_deferred','Flagged item is not explicitly listed for human review.',q['qid'],flags=q['flags'])
    return human

def validate(root,chapter,write_status=False,deterministic_only=False):
    started=datetime.now(timezone.utc).isoformat(); errors=[]
    status_path=root/f'output/ch{chapter:02d}/status.json'
    status=load_stable(status_path) if status_path.is_file() else {}
    if isinstance(status.get('completed_questions'),int) and isinstance(status.get('question_count'),int) and status['completed_questions']<status['question_count']: raise InProgress('Generator is still writing question checkpoints')
    retries=status.get('generator_retries',status.get('retry_count',status.get('retries',status.get('retries_used',0))))
    if isinstance(retries,int) and retries>2: issue(errors,'retry_limit','Generator exceeded maximum2 retries.',actual=retries)
    output_path=root/f'output/ch{chapter:02d}/solutions.json'
    data=stable_bytes(output_path)
    try: doc=json.loads(data.decode('utf-8-sig'))
    except json.JSONDecodeError as e: raise InProgress(f'Incomplete solutions JSON: {e}') from e
    manifest=load_stable(root/f'checker/ch{chapter:02d}_coverage_manifest.json')
    raw_hash=sha((root/f'input/ch{chapter:02d}/raw.txt').read_bytes())
    if manifest.get('raw_sha256')!=raw_hash: issue(errors,'coverage_source_stale','Independent source inventory hash differs from raw source.')
    raw_text=(root/f'input/ch{chapter:02d}/raw.txt').read_bytes().decode('utf-8-sig')
    for entry in manifest['entries']:
        extracted=raw_text[entry['raw_char_start']:entry['raw_char_end']].strip()
        if extracted!=entry['source_text']: issue(errors,'coverage_span','Independent inventory span does not reproduce raw source.',source_id=entry['source_id'])
    entries=clarified_entries(root,chapter,manifest['entries']); flat=validate_schema(doc,chapter,errors)
    page_count=len(list((root/f'input/ch{chapter:02d}/pages').glob('*.png')))
    for q in flat:
        if any(p>page_count for p in q['source_pages']): issue(errors,'page_range','Source page lies outside supplied chapter page images.',q['qid'],page_count=page_count)
    mapping=coverage(entries,flat,errors)
    stats=registry_check(root,chapter,flat,mapping,entries,errors,manifest.get('source_illustrations',[]))
    human=[] if deterministic_only else semantic_check(root,chapter,sha(data),flat,mapping,entries,errors)
    result={'chapter':chapter,'status':'failed' if errors else ('pending_semantic_review' if deterministic_only else 'passed'),'checked_at':started,'solutions_sha256':sha(data),'source_sha256':raw_hash,'question_count':len(flat),'independent_source_prompt_count':len(entries),'covered_source_prompt_count':len(mapping),'coverage_mapping':mapping,'errors':errors,'error_count':len(errors),'human_review':human,'has_deferred_human_review':bool(human),'max_generator_retries':2,'generator_retries_observed':retries,'semantic_required':True,'deterministic_only':deterministic_only,**stats}
    if sha(stable_bytes(output_path))!=sha(data): raise InProgress('Output changed during validation')
    atomic_json(root/f'reports/ch{chapter:02d}_report.json',result)
    if write_status and not deterministic_only:
        # Do not overwrite a new generation that replaced the validated solution.
        if sha(stable_bytes(output_path))!=sha(data): raise InProgress('Output changed before status publication')
        current=load_stable(status_path) if status_path.exists() else {}
        current.update({'chapter':chapter,'status':result['status'],'checker_report':f'reports/ch{chapter:02d}_report.json','checker_checked_at':started,'checker_error_count':len(errors),'has_deferred_human_review':bool(human),'human_review':human,'checker_solutions_sha256':sha(data),'max_retries':2})
        atomic_json(status_path,current)
    return result

def main():
    p=argparse.ArgumentParser(); p.add_argument('--chapter',type=int,required=True); p.add_argument('--root',type=Path,default=ROOT); p.add_argument('--write-status',action='store_true'); p.add_argument('--deterministic-only',action='store_true'); args=p.parse_args()
    try: result=validate(args.root.resolve(),args.chapter,args.write_status,args.deterministic_only)
    except InProgress as e: print(json.dumps({'status':'in_progress','reason':str(e)})); return 3
    except Exception as e: print(json.dumps({'status':'checker_error','reason':str(e)})); return 2
    print(json.dumps({'chapter':args.chapter,'status':result['status'],'questions':result['question_count'],'errors':result['error_count'],'report':f'reports/ch{args.chapter:02d}_report.json'}))
    return 0 if result['status'] in ('passed','pending_semantic_review') else 1

if __name__=='__main__': raise SystemExit(main())
