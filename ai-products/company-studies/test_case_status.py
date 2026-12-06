import unittest
from datetime import datetime, timedelta

from case_status import FLOWS, Case, demo

T0 = datetime(2026, 12, 1, 9, 0)


class FlowShapeTest(unittest.TestCase):
    def test_every_transition_points_at_a_defined_state_and_every_flow_can_finish(self):
        for name, (start, steps) in FLOWS.items():
            self.assertIn(start, steps, name)
            for state, step in steps.items():
                for nxt in step.next:
                    self.assertIn(nxt, steps, f"{name}: {state} -> {nxt}")
            seen, todo = set(), [start]
            while todo:
                s = todo.pop()
                if s not in seen:
                    seen.add(s)
                    todo += list(steps[s].next)
            self.assertTrue(any(steps[s].owner == "none" for s in seen), name)

    def test_end_states_have_no_clock_and_open_states_do_unless_the_customer_owns_them(self):
        for name, (_, steps) in FLOWS.items():
            for state, step in steps.items():
                self.assertEqual(step.owner == "none", step.sla_hours is None, f"{name}.{state}")
                self.assertTrue(step.says.strip())


class CaseTest(unittest.TestCase):
    def test_an_invalid_move_or_a_move_back_in_time_is_rejected(self):
        c = Case("razorpay_hold", T0)
        with self.assertRaises(ValueError):
            c.advance("decision", T0 + timedelta(hours=1))
        c.advance("info_requested", T0 + timedelta(hours=5))
        with self.assertRaises(ValueError):
            c.advance("info_received", T0)
        with self.assertRaises(ValueError):
            Case("made_up", T0)

    def test_status_says_who_must_act_and_by_when(self):
        c = Case("razorpay_hold", T0)
        s = c.status(T0 + timedelta(hours=2))
        self.assertEqual((s["owner"], s["overdue"]), ("company", False))
        self.assertEqual(s["due"], T0 + timedelta(hours=24))

    def test_a_company_step_past_its_time_is_overdue_and_escalates(self):
        c = Case("razorpay_hold", T0)
        late = T0 + timedelta(hours=30)
        self.assertTrue(c.status(late)["overdue"])
        self.assertTrue(c.needs_escalation(late))

    def test_waiting_on_the_customer_is_never_overdue(self):
        c = Case("razorpay_hold", T0)
        c.advance("info_requested", T0 + timedelta(hours=1))
        s = c.status(T0 + timedelta(days=10))
        self.assertEqual((s["owner"], s["overdue"]), ("customer", False))

    def test_a_case_open_too_long_escalates_even_when_on_time(self):
        c = Case("pinelabs_refund", T0)
        c.advance("sent_to_bank", T0 + timedelta(hours=1))
        c.advance("bank_processing", T0 + timedelta(hours=2))
        self.assertFalse(c.needs_escalation(T0 + timedelta(days=5)))
        self.assertTrue(c.needs_escalation(T0 + timedelta(days=15), max_days=14))

    def test_a_finished_case_never_escalates(self):
        c = Case("paypal_limitation", T0)
        c.advance("restored", T0 + timedelta(hours=3))
        self.assertTrue(c.status(T0 + timedelta(days=60))["finished"])
        self.assertFalse(c.needs_escalation(T0 + timedelta(days=60)))

    def test_the_timeline_names_who_must_act(self):
        lines = demo("razorpay_hold")
        self.assertTrue(any(line.startswith("Now:") for line in lines))
        self.assertIn("escalated", lines[-1])


if __name__ == "__main__":
    unittest.main()
