import unittest
from dataclasses import replace
from datetime import timedelta

from analysis import Result, compare, sample


class ReportingTests(unittest.TestCase):
    def test_readme_counts(self):
        overall, known, missing = compare(sample())
        self.assertEqual(overall, Result(80, 100))
        self.assertEqual(known, Result(68, 80))
        self.assertEqual(missing, Result(12, 20))
        self.assertAlmostEqual(100 * (known.rate - overall.rate), 5)

    def test_exactly_one_day_counts(self):
        row = sample()[0]
        limit = row.opened + timedelta(days=1)
        exact = replace(row, resolved=limit)
        later = replace(row, number=101, resolved=limit + timedelta(seconds=1))
        self.assertEqual(compare([exact, later])[0], Result(1, 2))

    def test_no_labels(self):
        row = replace(sample()[0], department="   ")
        overall, known, missing = compare([row])
        self.assertEqual(overall, missing)
        self.assertIsNone(known.rate)

    def test_empty_input(self):
        self.assertIsNone(compare([])[0].rate)

    def test_duplicate_id(self):
        row = sample()[0]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            compare([row, row])

    def test_negative_duration(self):
        row = sample()[0]
        with self.assertRaisesRegex(ValueError, "Negative duration"):
            compare([replace(row, resolved=row.opened - timedelta(seconds=1))])


if __name__ == "__main__":
    unittest.main()
