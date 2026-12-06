import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from value_model import (PARAMS, break_even_accounts, load, net_first_year, revenue_protected, sensitivity,
                         support_saved)

SCENARIOS = sorted((Path(__file__).parent / "scenarios").glob("*.json"))


def make(**kw):
    base = dict(name="t", unit="accounts", currency="Rs", accounts_per_year=1000, monthly_value=100, p_churn=0.2,
                reduction=0.5, lifetime_months=10, tickets_per_case=4, ticket_cost=10, ticket_reduction=0.5,
                build_cost=5000, basis={})
    base.update(kw)
    from value_model import Scenario
    return Scenario(**base)


class ModelTest(unittest.TestCase):
    def test_the_arithmetic_by_hand(self):
        s = make()
        self.assertEqual(revenue_protected(s), 1000 * 0.2 * 0.5 * 100 * 10)   # 100,000
        self.assertEqual(support_saved(s), 1000 * 4 * 0.5 * 10)               # 20,000
        self.assertEqual(net_first_year(s), 100_000 + 20_000 - 5_000)

    def test_break_even_is_where_net_is_zero(self):
        s = make()
        n = break_even_accounts(s)
        self.assertAlmostEqual(net_first_year(replace(s, accounts_per_year=n)), 0, places=6)

    def test_nothing_to_gain_means_no_break_even(self):
        self.assertEqual(break_even_accounts(make(p_churn=0, tickets_per_case=0)), float("inf"))

    def test_sensitivity_changes_only_the_named_input(self):
        s = make()
        rows = dict(sensitivity(s, "p_churn", [0.1, 0.4]))
        self.assertLess(rows[0.1], rows[0.4])
        with self.assertRaises(ValueError):
            sensitivity(s, "not_a_param", [1])

    def test_out_of_range_inputs_are_rejected(self):
        for bad in ({"p_churn": 1.5}, {"reduction": -0.1}, {"build_cost": -1}):
            with self.assertRaises(ValueError):
                make(**bad)


class ScenarioFilesTest(unittest.TestCase):
    def test_every_shipped_scenario_loads_and_labels_all_its_inputs(self):
        self.assertTrue(SCENARIOS)
        for path in SCENARIOS:
            s = load(path)
            self.assertEqual(set(PARAMS) - set(s.basis), set(), path.name)
            self.assertGreater(net_first_year(s) + s.build_cost, 0, path.name)

    def test_a_real_or_derived_input_without_a_source_is_rejected(self):
        raw = json.loads(SCENARIOS[0].read_text(encoding="utf-8"))
        raw["basis"]["monthly_value"] = {"status": "real", "note": "no source given"}
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            p.write_text(json.dumps(raw))
            with self.assertRaises(ValueError):
                load(p)

    def test_a_missing_basis_is_rejected(self):
        raw = json.loads(SCENARIOS[0].read_text(encoding="utf-8"))
        del raw["basis"]["p_churn"]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.json"
            p.write_text(json.dumps(raw))
            with self.assertRaises(ValueError):
                load(p)


if __name__ == "__main__":
    unittest.main()
