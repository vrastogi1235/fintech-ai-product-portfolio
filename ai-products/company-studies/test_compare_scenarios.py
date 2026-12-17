import unittest
from pathlib import Path

from compare_scenarios import HERE, lines, share_of_value_from_handling
from value_model import load, net_first_year


class CompareTest(unittest.TestCase):
    def setUp(self):
        self.paths = sorted((HERE / "scenarios").glob("*.json"))

    def test_there_is_one_row_per_shipped_scenario(self):
        self.assertEqual(len(self.paths), 3)
        self.assertEqual(len(lines(self.paths)), 2 + 3)

    def test_each_row_matches_the_model(self):
        for path, row in zip(self.paths, lines(self.paths)[2:]):
            s = load(path)
            self.assertIn(f"{s.currency} {net_first_year(s):,.0f}", row)

    def test_the_handling_share_is_a_fraction(self):
        for path in self.paths:
            self.assertTrue(0 <= share_of_value_from_handling(load(path)) <= 1)


if __name__ == "__main__":
    unittest.main()
