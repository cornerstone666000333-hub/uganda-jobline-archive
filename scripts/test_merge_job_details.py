import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('merge', Path(__file__).with_name('merge-job-details.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class MergeTests(unittest.TestCase):
    def test_matches_id_and_preserves_original_posting_dates(self):
        original = {'id': 1, 'published_at_utc': '2026-12-30T18:54:45Z', 'title': 'Original', 'closing_date': None}
        incoming = {'id': 1, 'published_at_utc': '2026-12-31', 'closing_date': '2027-01-07', 'closing_date_check_result': 'verified', 'datePosted': ['2026-12-31T05:11:00+03:00']}
        result = module.merge_record(original, incoming)
        self.assertEqual(result['published_at_utc'], original['published_at_utc'])
        self.assertEqual(result['title'], 'Original')
        self.assertEqual(result['closing_date'], '2027-01-07')
        self.assertEqual(result['datePosted'], incoming['datePosted'])
        self.assertIsNone(original['closing_date'])

    def test_conflicting_dates_remain_unknown(self):
        result = module.merge_record({'id': 1}, {'id': 1, 'closing_date': '2027-01-07', 'closing_date_check_result': 'conflicting_dates'})
        self.assertIsNone(result['closing_date'])
        self.assertEqual(result['open_status'], 'unknown')

    def test_never_merges_a_different_job(self):
        with self.assertRaises(ValueError):
            module.merge_record({'id': 1}, {'id': 2})


if __name__ == '__main__':
    unittest.main()