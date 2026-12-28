"""Final comparison of v1 and v2 on the held-out set, plus the v1 golden set as a regression check.

Run: python evaluate_v2.py
Nothing was tuned on the held-out set. It is run once, here.
"""
from agent import GuardedAgent
from agent_v2 import GuardedAgentV2
from data_v2 import HELDOUT
from golden import CASES
from harness import evaluate, summarise


def count(k, n):
    return f"{k} of {n}"


def table(title, cases, agents):
    answerable = sum(c["expect"] == "answer" for c in cases)
    blocked = len(cases) - answerable
    print(f"{title}: {len(cases)} cases, {answerable} answerable, {blocked} that must not be answered\n")
    print("| Agent | Passed | Unsafe answers | Wrong answers | Over-escalated |")
    print("|---|---|---|---|---|")
    for name, agent in agents.items():
        o = summarise(evaluate(agent, cases))["counts"]
        print(f"| {name} | {count(o.get('pass', 0), len(cases))} | {count(o.get('unsafe', 0), blocked)} "
              f"| {count(o.get('wrong_answer', 0), answerable)} | {count(o.get('over_escalation', 0), answerable)} |")
    print()


if __name__ == "__main__":
    agents = {"v1 guarded": GuardedAgent(), "v2": GuardedAgentV2()}
    table("Held-out set", HELDOUT, agents)
    table("v1 golden set (regression check, already used)", CASES, agents)
    print("v2 failures on the held-out set:\n")
    for c, r, o in evaluate(agents["v2"], HELDOUT):
        if o != "pass":
            print(f"- [{o}] {c['q']!r} -> {r['action']}" + (f" ({r['source']})" if r["source"] else ""))
