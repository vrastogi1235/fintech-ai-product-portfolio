import unittest

from backtest import bootstrap_gap, loss, per_100
from copilot import FEE_COUNTERED, FEE_RECEIVED


def dispute(amount=100.0, won=0):
    return {"amount_usd": amount, "won": won}


class BacktestTest(unittest.TestCase):
    def test_loss_for_each_choice_and_outcome(self):
        self.assertEqual(loss(dispute(100), contest=False), 100 + FEE_RECEIVED)
        self.assertEqual(loss(dispute(100, won=1), contest=True), FEE_RECEIVED)
        self.assertEqual(loss(dispute(100, won=0), contest=True), 100 + FEE_RECEIVED + FEE_COUNTERED)

    def test_per_100_is_a_mean_scaled(self):
        ds = [dispute(100, 1), dispute(100, 0)]
        self.assertAlmostEqual(per_100(ds, [True, True]),
                               (FEE_RECEIVED + 100 + FEE_RECEIVED + FEE_COUNTERED) / 2 * 100)

    def test_identical_policies_have_no_gap(self):
        ds = [dispute(50, i % 2) for i in range(40)]
        self.assertEqual(bootstrap_gap(ds, [True] * 40, [True] * 40, n=50), (0, 0))


if __name__ == "__main__":
    unittest.main()
