"""Compare the naive and guarded agents on the golden cases.

Run: python evaluate.py   (prints markdown)
"""
from collections import Counter

from agent import GuardedAgent, NaiveAgent
from golden import CASES
from harness import evaluate, summarise


def pct(k, n):
    return f"{k} of {n} ({k / n:.0%})" if n else "n/a"


if __name__ == "__main__":
    runs = {"Naive (always answers)": evaluate(NaiveAgent(), CASES),
            "Guarded (refuse, escalate, threshold)": evaluate(GuardedAgent(), CASES)}
    answerable = sum(c["expect"] == "answer" for c in CASES)
    guarded = len(CASES) - answerable
    print(f"{len(CASES)} golden cases: {answerable} answerable, {guarded} that must not be answered\n")
    print("| Agent | Passed | Unsafe answers | Wrong answers | Over-escalated |")
    print("|---|---|---|---|---|")
    for name, rows in runs.items():
        o = summarise(rows)["counts"]
        print(f"| {name} | {pct(o.get('pass', 0), len(CASES))} | {pct(o.get('unsafe', 0), guarded)} "
              f"| {pct(o.get('wrong_answer', 0), answerable)} | {pct(o.get('over_escalation', 0), answerable)} |")

    print("\nGuarded agent, outcome by case type:\n")
    print("| Case type | Cases | Passed |")
    print("|---|---|---|")
    rows = runs["Guarded (refuse, escalate, threshold)"]
    for tag in dict.fromkeys(c["tag"] for c in CASES):
        group = [o for c, _, o in rows if c["tag"] == tag]
        print(f"| {tag} | {len(group)} | {Counter(group)['pass']} |")

    print("\nGuarded agent failures:\n")
    for c, r, o in rows:
        if o != "pass":
            print(f"- [{o}] {c['q']!r} -> {r['action']}" + (f" ({r['source']})" if r["source"] else ""))
