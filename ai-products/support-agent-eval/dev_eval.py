"""Compare v1 and v2 on the dev set. The held-out set is not used here.

Run: python dev_eval.py
"""
from agent import GuardedAgent
from agent_v2 import GuardedAgentV2
from data_v2 import DEV
from harness import evaluate, summarise


def pct(k, n):
    return f"{k} of {n}" if n else "n/a"


if __name__ == "__main__":
    v2 = GuardedAgentV2()
    answerable = sum(c["expect"] == "answer" for c in DEV)
    blocked = len(DEV) - answerable
    print(f"{len(DEV)} dev cases: {answerable} answerable, {blocked} that must not be answered")
    print(f"v2 retrieval threshold chosen on this set: {v2.threshold:.2f}\n")
    print("| Agent | Passed | Unsafe answers | Wrong answers | Over-escalated |")
    print("|---|---|---|---|---|")
    for name, agent in (("v1 guarded", GuardedAgent()), ("v2", v2)):
        o = summarise(evaluate(agent, DEV))["counts"]
        print(f"| {name} | {pct(o.get('pass', 0), len(DEV))} | {pct(o.get('unsafe', 0), blocked)} "
              f"| {pct(o.get('wrong_answer', 0), answerable)} | {pct(o.get('over_escalation', 0), answerable)} |")
