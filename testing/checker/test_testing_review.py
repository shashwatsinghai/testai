"""Meaningful negative checks for revision preservation and literal-byte seals."""
import json
import tempfile
import unittest
from pathlib import Path
from testing_review import path_at, question_records, preservation


def sample():
    q = {'qid': 'ch05_fixed', 'number': '1', 'question_text': 'Unchanged prompt',
         'question_images': [], 'solution_steps': ['A'], 'final_answer': 'A',
         'solution_images': [], 'flags': [], 'source_pages': [1]}
    flagged = {**q, 'qid': 'ch05_flagged', 'flags': ['uncertain']}
    return {'chapter': 5, 'subject': 'Science', 'sections': [
        {'section_id': 'exercise', 'title': 'Exercises', 'questions': [q, flagged]}], 'important_points': ['Kept']}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


class RevisionTests(unittest.TestCase):
    def test_literal_whitespace_is_not_byte_identity(self):
        compact = json.dumps(sample()).encode()
        indented = json.dumps(sample(), indent=2).encode()
        self.assertEqual(question_records(compact)[1], question_records(indented)[1])
        self.assertNotEqual(question_records(compact)[2], question_records(indented)[2])

    def test_duplicate_literal_record_rejected(self):
        doc = sample()
        doc['sections'][0]['questions'].append(doc['sections'][0]['questions'][0])
        with self.assertRaises(ValueError):
            question_records(json.dumps(doc).encode())

    def test_reordered_record_cannot_silently_carry(self):
        doc = sample()
        q = doc['sections'][0]['questions'][0]
        doc['sections'][0]['questions'][0] = {'number': q.pop('number'), **q}
        with self.assertRaises(ValueError):
            question_records(json.dumps(doc).encode())

    def test_evidence_path_escape_rejected(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            with self.assertRaises(ValueError):
                path_at(Path(tmp), '../outside.json')

    def state(self, change):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            root = Path(tmp)
            old = sample()
            new = json.loads(json.dumps(old))
            change(new)
            write(root / 'reports/baseline/output/ch05/solutions.json', old)
            write(root / 'output/ch05/solutions.json', new)
            write(root / 'reports/baseline/ch05_semantic_review.json',
                  {'human_review': [{'qid': 'ch05_flagged'}]})
            return preservation(root, 5)

    def test_authorized_flagged_record_can_change(self):
        state = self.state(lambda d: d['sections'][0]['questions'][1].update(final_answer='Revised'))
        self.assertEqual(state['problems'], [])
        self.assertEqual(state['changed'], {'ch05_flagged'})

    def test_unflagged_answer_change_rejected(self):
        state = self.state(lambda d: d['sections'][0]['questions'][0].update(final_answer='Incorrect'))
        self.assertTrue(any('Unflagged question records changed' in p for p in state['problems']))

    def test_metadata_change_rejected(self):
        state = self.state(lambda d: d.update(important_points=['Changed']))
        self.assertTrue(any('metadata' in p for p in state['problems']))

    def test_question_removal_rejected(self):
        state = self.state(lambda d: d['sections'][0]['questions'].pop())
        self.assertTrue(any('inventory' in p for p in state['problems']))


if __name__ == '__main__':
    unittest.main()
