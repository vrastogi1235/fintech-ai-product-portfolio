import unittest
from datetime import datetime, timedelta

from generate import START, generate
from outage import flag_outages, in_outage


def attempt(i, minute, issuer, failed):
    t = START + timedelta(minutes=minute)
    return {"txn_id": f"T{i}", "ts": t.isoformat(timespec="minutes"), "issuer": issuer,
            "status": "failed" if failed else "success"}


class OutageTest(unittest.TestCase):
    def burst(self):
        # issuer A fails 8 times in 8 minutes; issuer B is healthy throughout
        rows = [attempt(i, i, "A", True) for i in range(8)]
        rows += [attempt(100 + i, i, "B", False) for i in range(8)]
        rows += [attempt(200, 9, "A", False), attempt(201, 9, "B", False)]
        return rows

    def test_a_failure_burst_is_flagged_for_that_issuer_only(self):
        flags = flag_outages(self.burst())
        self.assertTrue(flags["T200"])
        self.assertFalse(flags["T201"])

    def test_no_look_ahead_later_attempts_do_not_change_earlier_flags(self):
        rows = self.burst()
        full = flag_outages(rows)
        early = [r for r in rows if r["txn_id"] != "T200"]
        partial = flag_outages(early)
        for tid, flag in partial.items():
            self.assertEqual(flag, full[tid], tid)

    def test_an_attempts_own_outcome_does_not_affect_its_flag(self):
        base = self.burst()
        flipped = [dict(r, status="success") if r["txn_id"] == "T200" else r for r in base]
        self.assertEqual(flag_outages(base)["T200"], flag_outages(flipped)["T200"])

    def test_old_failures_age_out_of_the_window(self):
        rows = [attempt(i, i, "A", True) for i in range(8)] + [attempt(99, 200, "A", False)]
        self.assertFalse(flag_outages(rows)["T99"])

    def test_input_order_does_not_matter(self):
        rows = self.burst()
        self.assertEqual(flag_outages(rows), flag_outages(list(reversed(rows))))

    def test_windows_are_exposed_and_match_the_two_hour_rule(self):
        rows, windows = generate(2_000, seed=3, with_windows=True)
        self.assertEqual(len(rows), 2_000)
        start = windows["Bank A"][0]
        self.assertTrue(in_outage(windows, "Bank A", start + timedelta(minutes=119)))
        self.assertIsInstance(start, datetime)

    def test_generate_still_returns_just_rows_by_default(self):
        self.assertIsInstance(generate(100, seed=1), list)


if __name__ == "__main__":
    unittest.main()
