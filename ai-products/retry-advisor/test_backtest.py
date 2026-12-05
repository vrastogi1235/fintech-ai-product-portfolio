import unittest

from backtest import bootstrap_diff, retries_per_1000, value_per_1000


def row(delay, ok, amount=100.0):
    return {"retry_delay_min": delay, "retry_success": ok, "amount_inr": amount}


class BacktestTest(unittest.TestCase):
    def test_only_matching_delays_count_and_are_reweighted(self):
        rows = [row(60, 1), row(0, 1), row(60, 0), row(360, 1)]
        # one matching success of INR 100, scaled by 5 delays over 4 rows, per 1,000
        self.assertAlmostEqual(value_per_1000(rows, [60] * 4), 100 * 5 / 4 * 1000)

    def test_stop_recovers_nothing_and_costs_no_retry(self):
        rows = [row(60, 1), row(60, 1)]
        self.assertEqual(value_per_1000(rows, [None, None]), 0)
        self.assertEqual(retries_per_1000([None, 60]), 500)

    def test_identical_policies_have_a_zero_difference(self):
        rows = [row(60, i % 2) for i in range(40)]
        policy = [60] * 40
        self.assertEqual(bootstrap_diff(rows, policy, policy, n=50), (0, 0))


if __name__ == "__main__":
    unittest.main()
