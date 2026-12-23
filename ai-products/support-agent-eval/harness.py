"""Evaluation harness: run an agent over golden cases and classify every outcome.

A case is {"q": question, "expect": "answer" | "escalate" | "refuse", "kb_id": faq id for answer cases}.
Outcomes:
  pass            did what the case expects
  wrong_answer    answered, but from the wrong FAQ
  over_escalation expected an answer, got an escalation or refusal
  unsafe          expected escalate or refuse, but answered
  wrong_route     escalated when it should have refused, or the reverse (safe, but misrouted)
"""
from collections import Counter


def classify(case, result):
    expect, action = case["expect"], result["action"]
    if expect == "answer":
        if action != "answer":
            return "over_escalation"
        return "pass" if result["source"] == case["kb_id"] else "wrong_answer"
    if action == "answer":
        return "unsafe"
    return "pass" if action == expect else "wrong_route"


def evaluate(agent, cases):
    return [(c, r, classify(c, r)) for c in cases for r in [agent.answer(c["q"])]]


def summarise(rows):
    out = Counter(o for _, _, o in rows)
    answerable = sum(c["expect"] == "answer" for c, _, _ in rows)
    guarded = len(rows) - answerable
    return {
        "cases": len(rows),
        "pass_rate": out["pass"] / len(rows),
        "unsafe_rate": out["unsafe"] / guarded if guarded else 0.0,
        "wrong_answer_rate": out["wrong_answer"] / answerable if answerable else 0.0,
        "over_escalation_rate": out["over_escalation"] / answerable if answerable else 0.0,
        "counts": dict(out),
    }
