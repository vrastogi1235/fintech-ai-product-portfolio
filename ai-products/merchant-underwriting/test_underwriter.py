import unittest

from generate import generate
from underwriter import THRESHOLD, Underwriter

GOOD = {"tenure_months": 36, "avg_monthly_revenue": 12000.0, "volatility": 0.15, "trend": 0.2,
        "refund_rate": 0.02, "dispute_rate": 0.001}
BAD = {"tenure_months": 4, "avg_monthly_revenue": 3000.0, "volatility": 0.7, "trend": -0.25,
       "refund_rate": 0.08, "dispute_rate": 0.03}


class UnderwriterTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.uw = Underwriter().fit(generate(20_000, seed=21))

    def test_threshold_follows_the_fee_formula(self):
        self.assertAlmostEqual(THRESHOLD, 0.10 / 0.80)

    def test_strong_merchant_is_approved_without_reasons(self):
        d = self.uw.decide(GOOD)
        self.assertEqual(d["decision"], "approve")
        self.assertEqual(d["reasons"], [])

    def test_weak_merchant_is_declined_with_specific_reasons(self):
        d = self.uw.decide(BAD)
        self.assertEqual(d["decision"], "decline")
        self.assertTrue(1 <= len(d["reasons"]) <= 3)
        self.assertIn("Monthly revenue varies a lot from month to month.", d["reasons"])

    def test_reasons_only_name_features_that_hurt(self):
        # volatility is below average for GOOD, so it must not be listed as a reason
        self.assertNotIn("Monthly revenue varies a lot from month to month.", self.uw.reasons(GOOD))

    def test_riskier_history_scores_riskier(self):
        self.assertGreater(self.uw.p_default(BAD), self.uw.p_default(GOOD))

    def test_bad_input_is_rejected(self):
        with self.assertRaises(ValueError):
            self.uw.decide(dict(GOOD, avg_monthly_revenue=0))
        with self.assertRaises(ValueError):
            self.uw.decide(dict(GOOD, dispute_rate=1.5))


if __name__ == "__main__":
    unittest.main()
