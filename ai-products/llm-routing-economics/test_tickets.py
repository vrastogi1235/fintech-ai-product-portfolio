import unittest

from tickets import TIERS, generate, p_correct


class TicketsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tickets = generate(20_000, seed=5)

    def test_same_seed_same_tickets(self):
        self.assertEqual(generate(300, seed=2), generate(300, seed=2))

    def test_fields_are_in_range(self):
        for t in self.tickets[:2000]:
            self.assertTrue(0 <= t["difficulty"] <= 1 and 0 <= t["signal"] <= 1)
            self.assertGreaterEqual(t["input_tokens"], 300)
            self.assertGreaterEqual(t["output_tokens"], 50)

    def test_a_stronger_tier_never_fails_a_ticket_a_weaker_tier_solves(self):
        for t in self.tickets:
            solved = [t["correct"][m] for m in TIERS]
            self.assertEqual(solved, sorted(solved))  # False... then True... as tiers get stronger

    def test_stronger_tiers_are_right_more_often(self):
        rates = [sum(t["correct"][m] for t in self.tickets) / len(self.tickets) for m in TIERS]
        self.assertEqual(rates, sorted(rates))
        self.assertGreater(rates[-1] - rates[0], 0.15)

    def test_harder_tickets_are_solved_less_often(self):
        for m in TIERS:
            self.assertGreater(p_correct(m, 0.1), p_correct(m, 0.7))

    def test_the_difficulty_signal_is_informative_but_noisy(self):
        gap = sum(abs(t["signal"] - t["difficulty"]) for t in self.tickets) / len(self.tickets)
        self.assertTrue(0.05 < gap < 0.2, gap)


if __name__ == "__main__":
    unittest.main()
