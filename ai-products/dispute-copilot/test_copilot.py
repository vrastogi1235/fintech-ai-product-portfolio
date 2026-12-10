import unittest

from copilot import Copilot, breakeven
from generate import CHECKLIST, generate


class CopilotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.copilot = Copilot().fit(generate(20_000, seed=11))

    def test_breakeven_formula(self):
        self.assertAlmostEqual(breakeven(85, fee_countered=15), 0.15)
        self.assertAlmostEqual(breakeven(60), 0.2)

    def test_big_dispute_with_full_evidence_is_contested(self):
        full = list(CHECKLIST["duplicate"])
        self.assertEqual(self.copilot.advise("duplicate", 500, full)["action"], "contest")

    def test_tiny_dispute_with_no_evidence_is_accepted(self):
        self.assertEqual(self.copilot.advise("fraud", 8, [])["action"], "accept")

    def test_key_missing_item_triggers_gather_first(self):
        advice = self.copilot.advise("duplicate", 40, [])
        self.assertEqual(advice["action"], "gather_evidence")
        self.assertEqual(advice["missing"][0]["item"], "separate_order_records")

    def test_adding_the_top_item_raises_win_chance(self):
        advice = self.copilot.advise("not_received", 100, [])
        self.assertGreater(advice["missing"][0]["p_win_if_added"], advice["p_win"])

    def test_bad_input_is_rejected(self):
        with self.assertRaises(ValueError):
            self.copilot.advise("made_up", 50, [])
        with self.assertRaises(ValueError):
            self.copilot.advise("fraud", 50, ["receipts"])
        with self.assertRaises(ValueError):
            self.copilot.advise("fraud", 0, [])


if __name__ == "__main__":
    unittest.main()
