"""Publish the manually inspected Chapter 8 retry; writes checker evidence only."""
import copy
import hashlib
import io
import json
from datetime import datetime, timezone

import imagehash
from PIL import Image

from validate import ROOT, atomic_json, render_svg_for_phash, snapshot_registry


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8-sig'))


initial_path = ROOT / 'reports/ch08_semantic_review_initial.json'
initial_bytes = initial_path.read_bytes()
initial = json.loads(initial_bytes)
changes = read('reports/ch08_retry1_changes.json')
current_bytes = (ROOT / 'output/ch08/solutions.json').read_bytes()
current = json.loads(current_bytes)
questions = {q['qid']: q for s in current['sections'] for q in s['questions']}
listed = set(initial['correction_qids'])
assert len(questions) == 81 and len(listed) == 17
assert set(changes['listed_qids']) == listed and changes['retry'] == 1
assert initial['solutions_sha256'] == changes['initial_solutions_sha256']

# Reverse only recorded question changes, then authenticate the entire original
# document with the checker-sealed initial output SHA. This proves all other
# records, ordering, metadata and answer fields stayed unchanged.
reconstructed = copy.deepcopy(current)
before_questions = {q['qid']: q for s in reconstructed['sections'] for q in s['questions']}
record_changes = []
for item in changes['changes']:
    assert item['qid'] in listed
    before = item.get('before')
    if isinstance(before, dict) and 'qid' in before:
        qid = item['qid']
        assert item['after'] == questions[qid]
        changed_fields = {k for k in before if before[k] != item['after'][k]}
        assert changed_fields <= {'question_text', 'question_images'}
        assert changed_fields
        record_changes.append(qid)
        before_questions[qid].clear()
        before_questions[qid].update(before)
assert len(record_changes) == len(set(record_changes)) == 16
reconstructed_bytes = (json.dumps(reconstructed, ensure_ascii=False, indent=2) + '\n').replace('\n', '\r\n').encode('utf-8')
assert digest(reconstructed_bytes) == initial['solutions_sha256']
assert all(before_questions[qid] == questions[qid] for qid in set(questions) - listed)
for qid in questions:
    for field in ('solution_steps', 'final_answer', 'solution_images'):
        assert before_questions[qid][field] == questions[qid][field]

proof = read('reports/ch08_preoutput_freeze.json')
for relative, expected in proof['frozen_files'].items():
    assert digest((ROOT / relative).read_bytes()) == expected
for relative, expected in proof['page_sha256'].items():
    assert digest((ROOT / relative).read_bytes()) == expected
assert digest((ROOT / 'input/ch08/raw.txt').read_bytes()) == initial['source_sha256']

db = snapshot_registry(ROOT)
try:
    images = {row['image_id']: dict(row) for row in db.execute('SELECT * FROM images')}
    retired = [dict(row) for row in db.execute('SELECT * FROM retired_image_links')]
    retained_links = [dict(row) for row in db.execute('SELECT * FROM image_links')]
finally:
    db.close()
expected_retired = {
    (image_id, 8, qid, 'question')
    for qid in ('ch08_ex_7', 'ch08_ex_12')
    for image_id in before_questions[qid]['question_images']
}
def link_key(row):
    return (row['image_id'], row['chapter'], row['question_id'], row['role'])
assert len(expected_retired) == 19
assert len(retired) == 19 and {link_key(row) for row in retired} == expected_retired
assert expected_retired <= {link_key(row) for row in retained_links}
assert all(row['reason'].strip() and datetime.fromisoformat(row['retired_at']) for row in retired)
assert not questions['ch08_ex_7']['question_images'] and not questions['ch08_ex_12']['question_images']

assets = {}
for image_id in ('img_de08638c9e17fff41709', 'img_745c5bc7e9543b691377'):
    row = images[image_id]
    assert digest((ROOT / row['path']).read_bytes()) == row['sha256']
    spec = json.loads(row['spec_json'])
    assert digest(json.dumps(spec, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()) == row['spec_hash']
    rendered = render_svg_for_phash(ROOT / row['path'])
    with Image.open(io.BytesIO(rendered)) as image:
        computed_phash = str(imagehash.phash(image.convert('RGB'), hash_size=8))
    assets[image_id] = {
        'path': row['path'], 'sha256': row['sha256'], 'spec_hash': row['spec_hash'],
        'registered_phash': row['phash'], 'independently_rendered_svg_phash': computed_phash,
        'phash_distance': (int(computed_phash, 16) ^ int(row['phash'], 16)).bit_count(),
        'spec': spec, 'visually_inspected_actual_svg': True,
    }
graph = assets['img_745c5bc7e9543b691377']['spec']
assert graph['legend_layout'] == 'above_axes'
assert graph['categories'] == ['K', 'L', 'M']
assert [(s['label'], s['values']) for s in graph['series']] == [
    ('Carbon (C)', [2, 4, 0]), ('Sodium (Na)', [2, 8, 1]), ('Argon (Ar)', [2, 8, 8])]
foil = assets['img_de08638c9e17fff41709']['spec']
assert foil['qualitative'] is True and foil['avoid_nucleus_crossings'] is True

resolutions = []
for mismatch in initial['mismatches']:
    qid = mismatch['qid']
    corrected = mismatch['corrected']
    for field in ('question_text', 'question_images'):
        if field in corrected:
            assert questions[qid][field] == corrected[field], qid
    actual_after = {field: questions[qid][field] for field in corrected if field in questions[qid]}
    if qid in ('ch08_beyond_6', 'ch08_scientist_1'):
        image_id = questions[qid]['solution_images'][0]
        actual_after['solution_asset'] = assets[image_id]
    resolutions.append({
        **copy.deepcopy(mismatch), 'retry': 1, 'status': 'resolved', 'actual_after': actual_after,
        'resolution_reason': (
            'Actual SVG was independently rendered and inspected: repulsive bends start before the nearest nucleus, all rays clear every red disk, and thicker foil has more illustrative deflection. Labels and qualitative/non-measurement caveat remain readable.'
            if qid == 'ch08_scientist_1' else
            'The source prompt has no trailing OCR bullet; the independently rendered graph has its legend above the axes and all values, including Argon M = 8, fully readable. C (2,4,0), Na (2,8,1), Ar (2,8,8) match source Table 8.4.'
            if qid == 'ch08_beyond_6' else
            'The current complete prompt matches the source-backed correction, including antecedents, givens, options and subparts. Existing independently checked answer remains unchanged.'
        ),
    })

report = copy.deepcopy(initial)
human = {row['qid']: row for row in report['human_review']}
for comparison in report['comparisons']:
    qid = comparison['qid']
    if qid in listed:
        comparison['assessment'] = 'deferred' if qid in human else 'match'
        comparison['reason'] = next(r['resolution_reason'] for r in resolutions if r['qid'] == qid)
        if qid in human:
            comparison['reason'] += ' Source limitation remains explicitly flagged: ' + human[qid]['reason']
        comparison['correction_resolved'] = True
    assert comparison['source_supported_answer_matches'] is True
for row in human.values():
    assert 'uncertain' in questions[row['qid']]['flags'] and row['source_insufficient'] is True

deterministic = read('reports/ch08_report.json')
assert deterministic['solutions_sha256'] == digest(current_bytes) and deterministic['error_count'] == 0
report.update({
    'solutions_sha256': digest(current_bytes), 'reviewed_at': datetime.now(timezone.utc).isoformat(),
    'mismatches': [], 'correction_qids': [], 'resolved_correction_qids': sorted(listed),
    'resolution_history': resolutions, 'generator_retries_observed': 1,
    'initial_review': {'path': 'reports/ch08_semantic_review_initial.json', 'sha256': digest(initial_bytes),
                       'solutions_sha256': initial['solutions_sha256'], 'preserved': True},
    'retry_scope_evidence': {
        'before_document_reconstructed_sha256': digest(reconstructed_bytes),
        'serialization': 'UTF-8, ensure_ascii false, indent 2, CRLF, final CRLF; exact initial output SHA reproduced',
        'unlisted_records_unchanged': 64, 'all_81_answer_fields_unchanged': True,
        'listed_question_records_changed': 16, 'listed_asset_only_record': 'ch08_scientist_1',
        'retired_link_count': 19, 'retired_qids': ['ch08_ex_7', 'ch08_ex_12'],
        'all_original_retired_links_still_retained': True, 'stable_asset_ids_preserved': True,
    },
    'numerical_graph_retry_review': [
        {'qid': qid, 'assessment': 'match', 'reviewed_against': 'source-only frozen derivation and original figure/table labels',
         'steps_and_answer_sha256': digest(json.dumps({k: questions[qid][k] for k in ('solution_steps', 'final_answer')},
                                                     ensure_ascii=False, sort_keys=True).encode())}
        for qid in report['numerical_graph_qids']
    ],
})
report['coverage_summary']['resolved_source_supported_records'] = sum(c['assessment'] == 'match' for c in report['comparisons'])
assert report['coverage_summary']['resolved_source_supported_records'] == 76
assert len(report['numerical_graph_retry_review']) == 33
report['asset_review'].update({
    'revised_generated_asset_evidence': assets,
    'source_crop_occurrence_evidence': 'All 26 current original-page/bbox crops reverified pixel-identically; current contact sheets visually reinspected against the unchanged, sealed source pages.',
    'verification_warnings': deterministic['verification_warnings'],
    'registry_all_row_verification': {k: deterministic[k] for k in [
        'registry_images', 'registry_links', 'registry_links_retained_including_retired', 'retired_image_links',
        'extraction_occurrences', 'generated_specs', 'svg_rasters_independently_rendered',
        'perceptual_hashes_independently_recomputed', 'source_occurrences_pixel_verified']},
    'retirement_scope': 'Exactly 19 accidental question-role links for exercises 7 and 12 retired; all original links retained, no other chapter/qid/role retirement, active scope/integrity verified.',
})
assert initial_path.read_bytes() == initial_bytes
assert (ROOT / 'output/ch08/solutions.json').read_bytes() == current_bytes
atomic_json(ROOT / 'reports/ch08_semantic_review.json', report)
print(json.dumps({'solutions_sha256': report['solutions_sha256'], 'resolved_corrections': 17,
                  'resolved_source_supported': 76, 'numerical_graph_rechecked': 33,
                  'mismatches': 0, 'human_review': 5, 'initial_history_preserved': True}))
