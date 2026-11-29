import unittest

from advisor import RULES, advise
from analysis import best_delay, recovery_table
from generate import generate


class AdvisorTest(unittest.TestCase):
    def test_hard_decline_is_never_retried(self):
        self.assertEqual(advise("hard_decline")["action"], "stop")
        self.assertIsNone(advise("hard_decline")["delay_min"])

    def test_unknown_class_is_rejected(self):
        with self.assertRaises(ValueError):
            advise("made_up")

    def test_every_rule_is_near_best_on_the_data(self):
        table = recovery_table(generate(50_000, seed=7))
        for cls, (action, delay, _) in RULES.items():
            if action == "stop":
                continue
            best = table[(cls, best_delay(table, cls))][1]
            self.assertGreaterEqual(table[(cls, delay)][1], 0.85 * best, cls)


if __name__ == "__main__":
    unittest.main()
