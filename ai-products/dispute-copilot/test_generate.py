import unittest

from generate import BASE_WIN, CHECKLIST, REASON_MIX, generate, win_probability


class GenerateTest(unittest.TestCase):
    def test_lifts_sum_to_the_same_total_per_reason(self):
        for reason, items in CHECKLIST.items():
            self.assertAlmostEqual(sum(items.values()), 0.45, msg=reason)

    def test_every_reason_is_defined_everywhere(self):
        self.assertEqual(set(CHECKLIST), set(BASE_WIN))
        self.assertEqual(set(CHECKLIST), set(REASON_MIX))

    def test_same_seed_same_data(self):
        self.assertEqual(generate(500, seed=3), generate(500, seed=3))

    def test_full_evidence_wins_more_than_none(self):
        rows = generate(20_000, seed=2)
        def rate(rs):
            return sum(r["won"] for r in rs) / len(rs)
        full = [r for r in rows if len(r["evidence"]) == len(CHECKLIST[r["reason"]])]
        none = [r for r in rows if not r["evidence"]]
        self.assertGreater(rate(full), rate(none) + 0.2)

    def test_win_probability_stays_a_probability(self):
        for reason in CHECKLIST:
            self.assertLessEqual(win_probability(reason, list(CHECKLIST[reason])), 1)


if __name__ == "__main__":
    unittest.main()
