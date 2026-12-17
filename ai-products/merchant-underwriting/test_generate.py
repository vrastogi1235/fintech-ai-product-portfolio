import unittest

from generate import FEATURES, default_probability, features, generate


class GenerateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = generate(20_000, seed=5)

    def test_same_seed_same_data(self):
        self.assertEqual(generate(300, seed=9), generate(300, seed=9))

    def test_default_rate_is_plausible_for_the_design(self):
        rate = sum(r["defaulted"] for r in self.rows) / len(self.rows)
        self.assertTrue(0.05 < rate < 0.15, rate)

    def test_non_metro_is_more_volatile(self):
        def mean_vol(region):
            vs = [r["volatility"] for r in self.rows if r["region"] == region]
            return sum(vs) / len(vs)
        self.assertGreater(mean_vol("non_metro"), mean_vol("metro") + 0.03)

    def test_region_does_not_enter_the_default_odds(self):
        m = dict(self.rows[0])
        other = dict(m, region="metro" if m["region"] == "non_metro" else "non_metro")
        self.assertEqual(default_probability(m), default_probability(other))

    def test_feature_vector_has_the_documented_keys(self):
        self.assertEqual(list(features(self.rows[0])), FEATURES)

    def test_worse_history_means_higher_default_probability(self):
        good = dict(self.rows[0], volatility=0.15, trend=0.2, dispute_rate=0.0)
        bad = dict(good, volatility=0.6, trend=-0.2, dispute_rate=0.03)
        self.assertGreater(default_probability(bad), default_probability(good))


if __name__ == "__main__":
    unittest.main()
