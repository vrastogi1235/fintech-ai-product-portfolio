import json
import tempfile
import unittest
from pathlib import Path

from complaints import (COMPLAINT_THEMES, SIGNAL_THEMES, by_quarter, common_themes, load_file, source_mix,
                        split_signals, theme_counts, theme_share, validate_record)

ALLOWED = COMPLAINT_THEMES | SIGNAL_THEMES


def rec(i, company, themes, date="2026-01-15", summary="A merchant says funds were held for weeks."):
    return {"id": i, "company": company, "source": "reddit", "platform": "reddit", "date": date,
            "url": f"https://example.com/{i}", "themes": themes, "user_type": "merchant", "summary": summary}


class ValidateTest(unittest.TestCase):
    def test_a_clean_record_has_no_problems(self):
        self.assertEqual(validate_record(rec("a", "PayPal", ["settlement_hold"]), ALLOWED), [])

    def test_privacy_leaks_are_rejected(self):
        for text, label in (("Posted by u/someone about holds", "username"), ("Mail me at jo@example.com", "email"),
                            ("Call 98765 43210 for help", "phone"), ("See https://x.com/post", "link")):
            problems = validate_record(rec("a", "PayPal", ["other"], summary=text), ALLOWED)
            self.assertTrue(any(label in p for p in problems), (text, problems))

    def test_structural_problems_are_reported(self):
        self.assertIn("missing url", validate_record({**rec("a", "PayPal", ["other"]), "url": ""}, ALLOWED))
        self.assertTrue(validate_record(rec("a", "Stripe", ["other"]), ALLOWED))
        self.assertTrue(validate_record(rec("a", "PayPal", ["made_up"]), ALLOWED))
        self.assertTrue(validate_record(rec("a", "PayPal", ["other"], date="01/02/2026"), ALLOWED))
        self.assertTrue(validate_record(rec("a", "PayPal", ["other"], summary="word " * 80), ALLOWED))


class CountTest(unittest.TestCase):
    def setUp(self):
        self.records = [rec("1", "Razorpay", ["settlement_hold"]), rec("2", "Razorpay", ["settlement_hold", "support_unresponsive"]),
                        rec("3", "Razorpay", ["fees_pricing"], date="2026-05-01"),
                        rec("4", "PayPal", ["settlement_hold"]), rec("5", "PayPal", ["dispute_chargeback"]),
                        rec("6", "Pine Labs", ["settlement_hold", "emi_offer"]), rec("7", "Pine Labs", ["emi_offer"])]

    def test_theme_counts_count_a_record_once_per_theme(self):
        self.assertEqual(theme_counts(self.records, "Razorpay")["settlement_hold"], 2)
        self.assertEqual(theme_counts(self.records)["settlement_hold"], 4)

    def test_shares_are_per_company(self):
        self.assertAlmostEqual(theme_share(self.records, "PayPal")["settlement_hold"], 0.5)

    def test_a_common_theme_must_clear_the_bar_for_every_company(self):
        self.assertEqual(common_themes(self.records, 0.30), ["settlement_hold"])
        self.assertEqual(common_themes(self.records, 0.60), [])

    def test_quarters_and_sources(self):
        self.assertEqual(by_quarter(self.records, "Razorpay"), {"2026-Q1": 2, "2026-Q2": 1})
        self.assertEqual(source_mix(self.records)["reddit"], 7)

    def test_signals_are_split_from_complaints(self):
        mixed = self.records + [rec("8", "PayPal", ["hiring"])]
        complaints, signals = split_signals(mixed)
        self.assertEqual((len(complaints), len(signals)), (7, 1))


class LoadTest(unittest.TestCase):
    def test_company_files_tag_records_with_the_company_and_platform_files_keep_theirs(self):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / "a.json"
            a.write_text(json.dumps({"company": "Razorpay", "records": [{"id": "1", "themes": ["other"]}]}))
            b = Path(d) / "b.json"
            b.write_text(json.dumps({"platform": "app stores", "records": [{"id": "2", "company": "PayPal", "themes": ["other"]}]}))
            _, ra = load_file(a)
            _, rb = load_file(b)
        self.assertEqual((ra[0]["company"], ra[0]["platform"]), ("Razorpay", "Razorpay"))
        self.assertEqual((rb[0]["company"], rb[0]["platform"]), ("PayPal", "app stores"))


if __name__ == "__main__":
    unittest.main()
