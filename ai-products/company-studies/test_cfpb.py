import unittest

from cfpb import GROUPS, group_share, growth, load_cfpb, per_million, render

FIXTURE = {"company_string": "Test Co", "retrieved": "2026-01-01", "total": 100,
           "by_issue": {"A": 40, "B": 10, "C": 5}, "by_year": {"2024": 20, "2025": 80, "2026": 0},
           "by_response": {"Closed with explanation": 60, "Closed with monetary relief": 40}}


class CfpbTest(unittest.TestCase):
    def test_group_share_adds_the_listed_issues(self):
        self.assertEqual(group_share(FIXTURE, ("A", "B")), (50, 0.5))

    def test_an_issue_that_is_not_in_the_data_is_an_error_not_a_zero(self):
        with self.assertRaises(ValueError):
            group_share(FIXTURE, ("A", "Z"))

    def test_growth_and_per_million(self):
        self.assertEqual(growth(FIXTURE["by_year"], "2024", "2025"), 4.0)
        self.assertEqual(per_million(800, 400), 2.0)

    def test_the_render_names_the_total_and_each_section(self):
        text = render({**FIXTURE, "by_issue": {**FIXTURE["by_issue"], **{i: 1 for g in GROUPS.values() for i in g}}}, 400)
        self.assertIn("Test Co", text)
        for heading in ("| Issue |", "| Group |", "| Year |", "| How the company closed it |"):
            self.assertIn(heading, text)


class ShippedDataTest(unittest.TestCase):
    def test_the_saved_counts_are_consistent(self):
        c = load_cfpb()
        self.assertEqual(sum(c["by_year"].values()), c["total"])
        self.assertEqual(sum(c["by_response"].values()), c["total"])
        for issues in GROUPS.values():
            group_share(c, issues)  # raises if the CFPB's issue labels do not match
        self.assertTrue(c["queries"][0].startswith("https://www.consumerfinance.gov/"))


if __name__ == "__main__":
    unittest.main()
