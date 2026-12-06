"""A case timeline that always says what is happening, who has to act, and by when.

The posts behind these studies describe the same gap again and again: a case is open and
nobody can say what is outstanding, who owns it or when it ends. This is the smallest
model that closes that gap. The flows below are drafts. Every service-level time is a
placeholder to be set by the team that owns the process, not a figure from any company.

Run: python case_status.py razorpay_hold
"""
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class Step:
    owner: str                 # "company", "customer", "third_party" or "none" for an end state
    sla_hours: float | None    # time the owner has to move the case on, None when there is no clock
    says: str                  # the plain sentence the customer sees
    next: tuple                # states this one can move to


FLOWS = {
    "razorpay_hold": ("flagged", {
        "flagged": Step("company", 24, "Your settlement is on hold for a review. We will say what we need within a day.", ("info_requested", "released")),
        "info_requested": Step("customer", 72, "We need documents from you. The list is shown here.", ("info_received",)),
        "info_received": Step("company", 48, "We have your documents and are reviewing them.", ("verification", "decision", "info_requested")),
        "verification": Step("third_party", 120, "A verification step is with a third party.", ("decision", "info_requested")),
        "decision": Step("company", 24, "A decision is being recorded.", ("released", "closed_declined")),
        "released": Step("none", None, "Your settlement has been released.", ()),
        "closed_declined": Step("none", None, "The review ended with a decision. The reason and how to appeal are shown here.", ()),
    }),
    "pinelabs_refund": ("requested", {
        "requested": Step("company", 24, "Your refund request is received.", ("sent_to_bank", "rejected")),
        "sent_to_bank": Step("company", 48, "We are sending the instruction to your bank.", ("bank_processing",)),
        "bank_processing": Step("third_party", 168, "Your bank is processing the refund.", ("credited",)),
        "credited": Step("none", None, "The refund has been credited. The bank reference is shown here.", ()),
        "rejected": Step("none", None, "The request could not be processed. The reason is shown here.", ()),
    }),
    "paypal_limitation": ("limited", {
        "limited": Step("company", 24, "Your account has a limit. The reason category and what we need are shown here.", ("info_requested", "restored")),
        "info_requested": Step("customer", 72, "We need information from you. The list is shown here.", ("info_received",)),
        "info_received": Step("company", 72, "We have your information and are reviewing it.", ("review", "restored", "info_requested")),
        "review": Step("company", 120, "A specialist is reviewing your case.", ("restored", "closed_limited", "info_requested")),
        "restored": Step("none", None, "Your account limit has been lifted.", ()),
        "closed_limited": Step("none", None, "The review ended with a decision. The reason and how to appeal are shown here.", ()),
    }),
}


class Case:
    def __init__(self, flow, opened_at):
        if flow not in FLOWS:
            raise ValueError(f"unknown flow: {flow!r}")
        self.flow = flow
        self.start, self.steps = FLOWS[flow]
        self.events = [(opened_at, self.start)]

    @property
    def state(self):
        return self.events[-1][1]

    def advance(self, to, at):
        if to not in self.steps[self.state].next:
            raise ValueError(f"{self.state} cannot move to {to}")
        if at < self.events[-1][0]:
            raise ValueError("a case cannot move back in time")
        self.events.append((at, to))

    def status(self, now):
        step, since = self.steps[self.state], self.events[-1][0]
        due = since + timedelta(hours=step.sla_hours) if step.sla_hours else None
        return {"state": self.state, "owner": step.owner, "says": step.says, "since": since, "due": due,
                "overdue": bool(due and now > due and step.owner != "customer"),
                "days_open": (now - self.events[0][0]).total_seconds() / 86400,
                "finished": step.owner == "none"}

    def needs_escalation(self, now, max_days=14):
        """A company or third-party step past its time, or a case open too long, goes to a person."""
        s = self.status(now)
        return not s["finished"] and (s["overdue"] or s["days_open"] > max_days)

    def timeline(self, now):
        lines = [f"{at:%d %b %H:%M}  {state}: {self.steps[state].says}" for at, state in self.events]
        s = self.status(now)
        if not s["finished"]:
            who = {"company": "We", "customer": "You", "third_party": "A third party"}[s["owner"]]
            when = f" by {s['due']:%d %b %H:%M}" if s["due"] else ""
            lines.append(f"Now: {who} must act{when}." + (" This is overdue and has been escalated." if self.needs_escalation(now) else ""))
        return lines


def demo(flow):
    t0 = datetime(2026, 12, 1, 9, 0)
    case = Case(flow, t0)
    for hours, state in {"razorpay_hold": [(20, "info_requested"), (60, "info_received"), (80, "verification")],
                         "pinelabs_refund": [(10, "sent_to_bank"), (30, "bank_processing")],
                         "paypal_limitation": [(20, "info_requested"), (60, "info_received")]}[flow]:
        case.advance(state, t0 + timedelta(hours=hours))
    return case.timeline(t0 + timedelta(days=9))


if __name__ == "__main__":
    print("\n".join(demo(sys.argv[1] if len(sys.argv) > 1 else "razorpay_hold")))
