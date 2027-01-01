import unittest

from pricing import PRICES, cost


class PricingTest(unittest.TestCase):
    def test_a_million_input_tokens_costs_the_listed_input_price(self):
        self.assertAlmostEqual(cost("sonnet-5.5", 1_000_000, 0), 2.00)
        self.assertAlmostEqual(cost("haiku-5.5", 0, 1_000_000), 0.50)

    def test_cached_tokens_are_billed_at_the_cache_hit_price(self):
        full = cost("sonnet-5.5", 1_000_000, 0)
        half_cached = cost("sonnet-5.5", 1_000_000, 0, cached_tokens=500_000)
        self.assertAlmostEqual(half_cached, 0.5 * 2.00 + 0.5 * 0.10)
        self.assertLess(half_cached, full)

    def test_a_typical_ticket_costs_more_on_stronger_models(self):
        costs = [cost(m, 1_500, 250) for m in ("haiku-5.5", "sonnet-5.5", "opus-5.5", "fable-5.2")]
        self.assertEqual(costs, sorted(costs))
        self.assertAlmostEqual(costs[1], 0.0055)

    def test_scale_multiplies_the_price(self):
        self.assertAlmostEqual(cost("opus-5.5", 1_000, 100, scale=0.5), 0.5 * cost("opus-5.5", 1_000, 100))

    def test_bad_input_is_rejected(self):
        with self.assertRaises(ValueError):
            cost("made-up", 1, 1)
        with self.assertRaises(ValueError):
            cost("haiku-5.5", 100, 10, cached_tokens=200)
        with self.assertRaises(ValueError):
            cost("haiku-5.5", -1, 10)

    def test_every_model_has_input_output_and_cache_prices(self):
        for model, (inp, out, hit) in PRICES.items():
            self.assertTrue(0 < hit < inp < out, model)


if __name__ == "__main__":
    unittest.main()
