import unittest

from complaints import COMPANIES
from cross_company import MONEY_STUCK, load_all, platform_matrix, share, summary


def rec(i, company, themes, platform="reddit"):
    return {"id": i, "company": company, "source": platform, "platform": platform, "date": "2026-01-01",
            "url": "https://example.com", "themes": themes, "user_type": "merchant", "summary": "A paraphrase."}


class CrossCompanyTest(unittest.TestCase):
    def setUp(self):
        self.records = [rec("1", "Razorpay", ["support_unresponsive"]), rec("2", "Razorpay", ["settlement_hold"]),
                        rec("3", "PayPal", ["refund_delay", "support_unresponsive"]),
                        rec("4", "PayPal", ["fees_pricing"]), rec("5", "PayPal", ["fees_pricing"], platform="app stores")]

    def test_share_counts_a_post_once_if_it_has_any_listed_theme(self):
        rows = [r for r in self.records if r["company"] == "PayPal" and r["platform"] == "reddit"]
        self.assertEqual(share(rows, MONEY_STUCK), 0.5)
        self.assertEqual(share([], MONEY_STUCK), 0.0)

    def test_the_matrix_has_one_row_per_source_and_company(self):
        lines = platform_matrix(self.records).splitlines()[2:]
        self.assertEqual(len(lines), 3)
        self.assertIn("| reddit | PayPal | 2 | 50% | 50% |", lines)

    def test_summary_names_each_company_present(self):
        text = summary(self.records)
        self.assertIn("## Razorpay", text)
        self.assertIn("## PayPal", text)
        self.assertNotIn("## Pine Labs", text)

    def test_the_shipped_data_loads_and_covers_the_companies_that_have_records(self):
        records = load_all()
        self.assertTrue(records)
        self.assertTrue({r["company"] for r in records} <= COMPANIES)


if __name__ == "__main__":
    unittest.main()
