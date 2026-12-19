import unittest

from backtest import bootstrap_gap, profit, region_stats, total_profit
from underwriter import FEE, LOSS_GIVEN_DEFAULT


def merchant(defaulted=0, revenue=1000.0, region="metro"):
    return {"defaulted": defaulted, "avg_monthly_revenue": revenue, "region": region}


class BacktestTest(unittest.TestCase):
    def test_profit_per_outcome(self):
        self.assertEqual(profit(merchant(0, 1000)), FEE * 1000)
        self.assertEqual(profit(merchant(1, 1000)), -LOSS_GIVEN_DEFAULT * 1000)

    def test_only_approved_merchants_count(self):
        ms = [merchant(0), merchant(1)]
        self.assertEqual(total_profit(ms, [True, False]), FEE * 1000)
        self.assertEqual(total_profit(ms, [False, False]), 0)

    def test_region_stats(self):
        ms = [merchant(0, region="metro"), merchant(1, region="metro"), merchant(0, region="non_metro")]
        self.assertEqual(region_stats(ms, [True, True, False], "metro"), (1.0, 0.5))
        self.assertEqual(region_stats(ms, [True, True, False], "non_metro"), (0.0, 0.0))

    def test_identical_policies_have_no_gap(self):
        ms = [merchant(i % 5 == 0) for i in range(50)]
        self.assertEqual(bootstrap_gap(ms, [True] * 50, [True] * 50, n=50), (0, 0))


if __name__ == "__main__":
    unittest.main()
