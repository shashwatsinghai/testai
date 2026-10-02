"""Revision evidence chain. Never edits solutions, registry, or original seals."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import os
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
POLICY = 'supplied textbook plus user-authorized primary-source research'
ORIGINAL_POLICY = 'supplied raw text and page images only'
BASELINE_SEAL = 'reports/testing_baseline_evidence.json'
FREEZE = 'reports/testing_precomparison_freeze.json'
DERIVATIONS = 'reports/testing_independent_answers.json'
LEDGER = 'reports/research_sources.json'
LEDGER_REVIEW = 'reports/testing_research_ledger_review.json'
DECISIONS = 'reports/testing_revision_decisions.json'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def path_at(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('Evidence path escapes testing workspace')
    return path


def digest(root, relative):
    return sha(path_at(root, relative).read_bytes())


def read(root, relative):
    return json.loads(path_at(root, relative).read_text(encoding='utf-8-sig'))


def atomic(root, relative, document):
    path = path_at(root, relative)
    tmp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    with tmp.open('w', encoding='utf-8', newline='\n') as stream:
        json.dump(document, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(tmp, path)


def question_records(data):
    """Hash literal question-object UTF-8 bytes, including internal whitespace."""
    text = data.decode('utf-8-sig')
    document = json.loads(text)
    questions = {q['qid']: q for s in document['sections'] for q in s['questions']}
    records = {}
    decoder = json.JSONDecoder()
    # All generated records begin with qid. A reordered record is a change,
    # rather than silently being accepted as byte-identical preservation.
    for match in re.finditer(r'\{\s*"qid"\s*:', text):
        q, end = decoder.raw_decode(text, match.start())
        if q.get('qid') in records:
            raise ValueError('Duplicate literal qid record')
        records[q['qid']] = sha(text[match.start():end].encode('utf-8'))
    if set(records) != set(questions):
        raise ValueError('Literal question record inventory is incomplete')
    return document, questions, records


def original_flags(root, chapter):
    return {r['qid'] for r in read(root, f'reports/baseline/ch{chapter:02d}_semantic_review.json')['human_review']}


def seal_baseline(root):
    """Called after independent derivations froze; only reads original evidence."""
    if path_at(root, BASELINE_SEAL).exists():
        raise ValueError('Baseline seal already exists; it must not be overwritten')
    freeze = read(root, FREEZE)
    if digest(root, DERIVATIONS) != freeze['derivations_sha256']:
        raise ValueError('Derivations do not match precomparison freeze')
    files = {}
    chapters = {}
    for chapter in range(5, 9):
        prefix = f'ch{chapter:02d}'
        solution_path = f'reports/baseline/output/{prefix}/solutions.json'
        doc, questions, records = question_records(path_at(root, solution_path).read_bytes())
        semantic = read(root, f'reports/baseline/{prefix}_semantic_review.json')
        report = read(root, f'reports/baseline/{prefix}_report.json')
        if report['status'] != 'passed' or semantic['status'] != 'completed':
            raise ValueError('Only passed/completed original reviews may carry forward')
        if semantic['source_policy'] != ORIGINAL_POLICY or semantic['derived_before_output_read'] is not True:
            raise ValueError('Original independent review provenance is invalid')
        solution_hash = digest(root, solution_path)
        if semantic['solutions_sha256'] != solution_hash or report['solutions_sha256'] != solution_hash:
            raise ValueError('Original review does not identify the original solution bytes')
        if doc['chapter'] != chapter:
            raise ValueError('Original chapter identity differs')
        for rel in (solution_path, f'reports/baseline/{prefix}_semantic_review.json',
                    f'reports/baseline/{prefix}_report.json', f'checker/{prefix}_coverage_manifest.json',
                    f'checker/{prefix}_independent_answers.json'):
            files[rel] = digest(root, rel)
        if chapter != 5:
            rel = f'reports/{prefix}_preoutput_freeze.json'
            files[rel] = digest(root, rel)
        chapters[str(chapter)] = {'question_count': len(questions), 'literal_record_sha256': records,
                                  'original_flagged_qids': sorted(original_flags(root, chapter))}
    seal = {'schema_version': 1, 'sealed_utc': datetime.now(timezone.utc).isoformat(),
            'precomparison_freeze_sha256': digest(root, FREEZE), 'files': files, 'chapters': chapters,
            'scope': 'Original passed reviews and untouched independent files sealed for exact-byte carry-forward.'}
    atomic(root, BASELINE_SEAL, seal)
    return seal


def check_evidence(root):
    problems = []
    freeze = read(root, FREEZE)
    derived = read(root, DERIVATIONS)
    seal = read(root, BASELINE_SEAL)
    if freeze.get('output_read_before_freeze') is not False or freeze.get('baseline_solution_read_before_freeze') is not False or freeze.get('generator_read_before_freeze') is not False:
        problems.append('Independent precomparison chronology is missing')
    if not freeze.get('explicit_precomparison_statement') or freeze.get('qid_count') != 54:
        problems.append('Independent freeze is incomplete')
    if digest(root, DERIVATIONS) != freeze.get('derivations_sha256'):
        problems.append('Independent derivations changed after their freeze')
    if digest(root, FREEZE) != seal.get('precomparison_freeze_sha256'):
        problems.append('Precomparison freeze changed after baseline seal')
    if freeze.get('source_policy') != POLICY or derived.get('source_policy') != POLICY:
        problems.append('Revision source authorization policy differs')
    qids = {a['qid'] for a in derived.get('answers', [])}
    expected = set().union(*(original_flags(root, c) for c in range(5, 9)))
    if qids != expected or set(freeze.get('original_flagged_qids', [])) != expected:
        problems.append('Independent derivations do not cover all original flagged qids')
    sources = {**freeze.get('raw_source_sha256', {}), **freeze.get('source_image_sha256', {})}
    sources['input/reference_ch04/9_sci_ch4_full_text.txt'] = freeze.get('reference_source_text_sha256')
    for rel, expected_sha in {**seal['files'], **sources}.items():
        if digest(root, rel) != expected_sha:
            problems.append('Sealed evidence changed: ' + rel)
    ledger_review = read(root, LEDGER_REVIEW)
    ledger = read(root, LEDGER)
    if ledger_review.get('status') != 'validated' or ledger_review.get('primary_sources_checked') is not True or ledger_review.get('textbook_alignment_checked') is not True:
        problems.append('Research ledger lacks independent primary-source/alignment validation')
    if ledger_review.get('ledger_sha256') != digest(root, LEDGER):
        problems.append('Research ledger changed after validation')
    if not ledger_review.get('verified_urls') or ledger_review.get('source_policy') != POLICY:
        problems.append('Research ledger review is incomplete')
    if ledger.get('policy') != POLICY or not ledger.get('authorized_by'):
        problems.append('Research ledger lacks the explicit authorized source policy')
    rows = ledger.get('sources', [])
    audited = {r.get('source_id'): r for r in ledger_review.get('reviewed_sources', [])}
    ids = [r.get('source_id') for r in rows]
    if len(ids) != len(set(ids)) or set(ids) != set(audited):
        problems.append('Research ledger inventory differs from independent source review')
    primary_domains = ('ncert.nic.in', 'iitk.ac.in', 'stanford.edu', 'nih.gov', 'acs.org',
                       'umn.edu', 'imperial.ac.uk', 'colorado.edu', 'ox.ac.uk', 'energy.gov', 'barc.gov.in')
    for row in rows:
        parsed = urlparse(row.get('url', ''))
        host = parsed.hostname or ''
        if parsed.scheme != 'https' or not any(host == dom or host.endswith('.' + dom) for dom in primary_domains):
            problems.append('Research ledger source is outside its reviewed primary publishers: ' + str(row.get('source_id')))
        if not row.get('title') or not row.get('publisher') or not row.get('supported_claims') or not set(row.get('qids', [])) <= expected:
            problems.append('Research ledger source evidence/scope is incomplete: ' + str(row.get('source_id')))
        audit = audited.get(row.get('source_id'), {})
        if audit.get('url') != row.get('url') or audit.get('claims_match') is not True or audit.get('primary_provenance') is not True:
            problems.append('Research ledger claim/provenance lacks independent approval: ' + str(row.get('source_id')))
    return problems


def preservation(root, chapter):
    prefix = f'ch{chapter:02d}'
    old_doc, old, old_records = question_records(path_at(root, f'reports/baseline/output/{prefix}/solutions.json').read_bytes())
    new_doc, new, new_records = question_records(path_at(root, f'output/{prefix}/solutions.json').read_bytes())
    permitted = original_flags(root, chapter)
    problems = []
    if set(old) != set(new):
        problems.append('Question inventory changed outside revision scope')
    carried = {q for q in old.keys() & new.keys() if old_records[q] == new_records[q]}
    changed = set(new) - carried
    if changed - permitted:
        problems.append('Unflagged question records changed: ' + ', '.join(sorted(changed - permitted)))
    # Restore only permitted question records before comparing all nonquestion
    # chapter/section metadata, order and important points.
    restored = json.loads(json.dumps(new_doc))
    for section in restored['sections']:
        section['questions'] = [old.get(q['qid'], q) if q['qid'] in permitted else q for q in section['questions']]
    if restored != old_doc:
        problems.append('Chapter metadata/order or unflagged answers were changed')
    return {'problems': problems, 'old': old, 'new': new, 'old_records': old_records,
            'new_records': new_records, 'carried': carried, 'changed': changed, 'permitted': permitted}


def verify_revision_chain(root, chapter, review, solutions_sha):
    """Called by the regular validator; deterministic checks cannot create approval."""
    problems = check_evidence(root)
    state = preservation(root, chapter)
    problems.extend(state['problems'])
    chain = review.get('revision_evidence_chain', {})
    expected_paths = {'baseline_seal': BASELINE_SEAL, 'precomparison_freeze': FREEZE,
                      'independent_derivations': DERIVATIONS, 'research_ledger': LEDGER,
                      'research_ledger_review': LEDGER_REVIEW, 'revision_decisions': DECISIONS,
                      'revision_comparison': f'reports/ch{chapter:02d}_revision_comparison.json'}
    for name, relative in expected_paths.items():
        if chain.get(name + '_path') != relative or chain.get(name + '_sha256') != digest(root, relative):
            problems.append('Evidence-chain hash/path differs: ' + name)
    if chain.get('original_flagged_qids') != sorted(state['permitted']) or chain.get('changed_qids') != sorted(state['changed']):
        problems.append('Revision scope/changed-record evidence differs')
    carry = chain.get('carry_forward_record_sha256', {})
    if set(carry) != state['carried'] - state['permitted']:
        problems.append('Carry-forward inventory differs')
    for qid, value in carry.items():
        if value != state['old_records'].get(qid) or value != state['new_records'].get(qid):
            problems.append('Carry-forward record differs: ' + qid)
    fresh = chain.get('freshly_reviewed_record_sha256', {})
    if set(fresh) != state['permitted']:
        problems.append('Original flagged record lacks fresh revision review')
    for qid, value in fresh.items():
        if value != state['new_records'].get(qid):
            problems.append('Fresh revision record differs: ' + qid)
    decisions = read(root, DECISIONS)
    if decisions.get('solutions_sha256', {}).get(str(chapter)) != solutions_sha:
        problems.append('Manual revision decisions do not identify this solution SHA')
    if decisions.get('precomparison_freeze_sha256') != digest(root, FREEZE):
        problems.append('Manual decisions lack frozen-derivation provenance')
    rows = [r for r in decisions.get('comparisons', []) if r.get('qid') in state['permitted']]
    if len(rows) != len(state['permitted']) or {r['qid'] for r in rows} != state['permitted']:
        problems.append('Manual revision comparisons do not cover every original flag exactly once')
    for row in rows:
        q = state['new'][row['qid']]
        if row.get('assessment') not in ('match', 'mismatch', 'deferred') or not row.get('reason'):
            problems.append('Manual comparison is incomplete: ' + row['qid'])
        if row.get('observed_final_answer') != q['final_answer'] or row.get('observed_solution_steps') != q['solution_steps']:
            problems.append('Compared solution differs: ' + row['qid'])
    comparison = read(root, expected_paths['revision_comparison'])
    if comparison.get('solutions_sha256') != solutions_sha or comparison.get('reviewed_qids') != sorted(state['permitted']):
        problems.append('Revision comparison report is stale/incomplete')
    expected_fresh = {r['qid']: r for r in rows}
    actual_fresh = {r['qid']: r for r in review.get('comparisons', []) if r.get('qid') in state['permitted']}
    if actual_fresh != expected_fresh:
        problems.append('Semantic report differs from manually approved comparisons')
    baseline = read(root, f'reports/baseline/ch{chapter:02d}_semantic_review.json')
    expected_carried_answers = [a for a in baseline['independent_answers'] if a['qid'] not in state['permitted']]
    actual_carried_answers = [a for a in review.get('independent_answers', []) if a['qid'] not in state['permitted']]
    if actual_carried_answers != expected_carried_answers:
        problems.append('Carried independent derivations differ from original seal')
    baseline_comparisons = [r for r in baseline['comparisons'] if r['qid'] not in state['permitted']]
    carried_comparisons = [r for r in review.get('comparisons', []) if r['qid'] not in state['permitted']]
    if carried_comparisons != baseline_comparisons:
        problems.append('Carried semantic decisions differ from original seal')
    derived = {a['qid']: a for a in read(root, DERIVATIONS)['answers']}
    actual_answers = {a['qid']: a for a in review.get('independent_answers', []) if a.get('qid') in state['permitted']}
    for qid in state['permitted']:
        expected_answer = {'qid': qid, 'answer': derived[qid]['expected'], 'constraints': derived[qid]['constraints'],
                           'source_evidence': derived[qid]['source_evidence'], 'research_source_ids': derived[qid]['research'],
                           'expected_answer_origin': 'fresh precomparison frozen revision derivation'}
        if actual_answers.get(qid) != expected_answer:
            problems.append('Fresh derivation differs from frozen expected answer: ' + qid)
    return problems


def publish(root, chapter):
    problems = check_evidence(root)
    state = preservation(root, chapter)
    problems.extend(state['problems'])
    decisions = read(root, DECISIONS)
    current_sha = digest(root, f'output/ch{chapter:02d}/solutions.json')
    if decisions.get('solutions_sha256', {}).get(str(chapter)) != current_sha:
        problems.append('Manual decisions are stale')
    if problems:
        raise ValueError('; '.join(problems))
    baseline = read(root, f'reports/baseline/ch{chapter:02d}_semantic_review.json')
    derivations = {a['qid']: a for a in read(root, DERIVATIONS)['answers']}
    rows = [r for r in decisions['comparisons'] if r['qid'] in state['permitted']]
    if len(rows) != len(state['permitted']) or {r['qid'] for r in rows} != state['permitted']:
        raise ValueError('Fresh manual revision comparisons incomplete')
    fresh_answers = [{'qid': q, 'answer': derivations[q]['expected'], 'constraints': derivations[q]['constraints'],
                      'source_evidence': derivations[q]['source_evidence'], 'research_source_ids': derivations[q]['research'],
                      'expected_answer_origin': 'fresh precomparison frozen revision derivation'} for q in sorted(state['permitted'])]
    comparisons = [r for r in baseline['comparisons'] if r['qid'] not in state['permitted']] + rows
    human = []
    for q in state['new'].values():
        if q['flags']:
            row = next((r for r in rows if r['qid'] == q['qid']), None)
            if not row or not row.get('human_review_reason'):
                raise ValueError('Flagged question requires explicit human-review evidence: ' + q['qid'])
            human.append({'qid': q['qid'], 'flags': q['flags'], 'reason': row['human_review_reason'], 'source_insufficient': True})
    mismatch_rows = [r for r in decisions.get('mismatches', []) if r['qid'] in state['permitted']]
    revision = {'chapter': chapter, 'reviewer': 'fresh independent Science revision checker',
                'solutions_sha256': current_sha, 'reviewed_qids': sorted(state['permitted']),
                'changed_qids': sorted(state['changed']), 'comparisons': rows,
                'before_after': [{'qid': q, 'before_steps': state['old'][q]['solution_steps'],
                                  'before_final': state['old'][q]['final_answer'], 'after_steps': state['new'][q]['solution_steps'],
                                  'after_final': state['new'][q]['final_answer']} for q in sorted(state['permitted'])],
                'mismatches': mismatch_rows, 'mismatch_history': [m for m in decisions.get('mismatch_history', []) if m['qid'] in state['permitted']],
                'derivations_sha256': digest(root, DERIVATIONS), 'precomparison_freeze_sha256': digest(root, FREEZE),
                'research_ledger_sha256': digest(root, LEDGER), 'reviewed_at': datetime.now(timezone.utc).isoformat()}
    revision_path = f'reports/ch{chapter:02d}_revision_comparison.json'
    atomic(root, revision_path, revision)
    chain = {'original_flagged_qids': sorted(state['permitted']), 'changed_qids': sorted(state['changed']),
             'carry_forward_record_sha256': {q: state['new_records'][q] for q in sorted(state['carried'] - state['permitted'])},
             'freshly_reviewed_record_sha256': {q: state['new_records'][q] for q in sorted(state['permitted'])}}
    for name, relative in {'baseline_seal': BASELINE_SEAL, 'precomparison_freeze': FREEZE,
                           'independent_derivations': DERIVATIONS, 'research_ledger': LEDGER,
                           'research_ledger_review': LEDGER_REVIEW, 'revision_decisions': DECISIONS,
                           'revision_comparison': revision_path}.items():
        chain[name + '_path'] = relative
        chain[name + '_sha256'] = digest(root, relative)
    semantic = {**baseline, 'reviewer': 'fresh independent Science revision checker with sealed original carry-forward',
                'source_policy': POLICY, 'solutions_sha256': current_sha, 'derived_before_output_read': True,
                'sampled_qids': sorted(set(baseline['sampled_qids']) | state['permitted']),
                'independent_answers': [a for a in baseline['independent_answers'] if a['qid'] not in state['permitted']] + fresh_answers,
                'comparisons': comparisons, 'mismatches': mismatch_rows, 'human_review': human,
                'status': 'completed', 'reviewed_at': revision['reviewed_at'], 'revision_evidence_chain': chain}
    problems = verify_revision_chain(root, chapter, semantic, current_sha)
    if problems:
        raise ValueError('; '.join(problems))
    atomic(root, f'reports/ch{chapter:02d}_semantic_review.json', semantic)
    return {'chapter': chapter, 'solutions_sha256': current_sha, 'fresh_reviews': len(rows),
            'carried_records': len(chain['carry_forward_record_sha256']), 'remaining_human_review': len(human)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seal-baseline', action='store_true')
    parser.add_argument('--chapter', type=int, choices=range(5, 9))
    args = parser.parse_args()
    if args.seal_baseline:
        result = seal_baseline(ROOT)
        print(json.dumps({'status': 'baseline_sealed', 'files': len(result['files'])}))
    elif args.chapter:
        print(json.dumps(publish(ROOT, args.chapter)))
    else:
        parser.error('Choose --seal-baseline or --chapter')


if __name__ == '__main__':
    main()
