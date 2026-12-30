import unittest

from backtest_outage import mean_delay
from generate import generate
from model_outage import RetryModelOutage
from outage import flag_outages


class OutageModelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = generate(50_000, 7)
        flags = flag_outages(rows)
        cls.failed = [dict(r, outage=flags[r["txn_id"]]) for r in rows if r["status"] == "failed"]
        cls.model = RetryModelOutage().fit(cls.failed)

    def test_features_carry_the_outage_flag(self):
        row = dict(self.failed[0], outage=True)
        f = RetryModelOutage.features(row, 60)
        self.assertTrue(f["cls_delay_out"].endswith("|60|1"))
        self.assertIn("cls_delay", f)

    def test_still_stops_on_hard_declines(self):
        row = next(r for r in self.failed if r["failure_class"] == "hard_decline")
        self.assertEqual(self.model.decide(row)["action"], "stop")

    def test_decisions_use_known_delays_only(self):
        for r in self.failed[:200]:
            d = self.model.decide(r)["delay_min"]
            self.assertTrue(d is None or d in (0, 5, 60, 360, 1440))

    def test_mean_delay_ignores_stops(self):
        self.assertEqual(mean_delay([None, 60, 360]), 210)
        self.assertEqual(mean_delay([None, None]), 0.0)


if __name__ == "__main__":
    unittest.main()
