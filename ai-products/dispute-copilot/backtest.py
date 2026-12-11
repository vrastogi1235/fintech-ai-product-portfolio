"""Backtest: contest everything vs accept everything vs the copilot, on held-out disputes.

Train on the first 70% of disputes, score the rest. Net loss per dispute:
accept = amount + received fee; contest = received fee on a win, plus amount and
countered fee on a loss. The copilot contests only when its advice is "contest";
"gather_evidence" counts as accept, because evidence gathering cannot be replayed from logs.
Limit: simulated data, and the model learns the simulator's own win odds.

Run: python backtest.py
"""
import random

from copilot import FEE_COUNTERED, FEE_RECEIVED, Copilot
from generate import generate


def loss(d, contest):
    if not contest:
        return d["amount_usd"] + FEE_RECEIVED
    return FEE_RECEIVED if d["won"] else d["amount_usd"] + FEE_RECEIVED + FEE_COUNTERED


def per_100(disputes, decisions):
    return sum(loss(d, c) for d, c in zip(disputes, decisions)) / len(disputes) * 100


def bootstrap_gap(disputes, a, b, n=300, seed=1):
    """95% interval for loss(a) - loss(b) per 100 disputes. Negative means a loses less."""
    rng, gaps = random.Random(seed), []
    for _ in range(n):
        idx = [rng.randrange(len(disputes)) for _ in disputes]
        sample = [disputes[i] for i in idx]
        gaps.append(per_100(sample, [a[i] for i in idx]) - per_100(sample, [b[i] for i in idx]))
    gaps.sort()
    return gaps[int(0.025 * n)], gaps[int(0.975 * n)]


if __name__ == "__main__":
    data = generate(20_000, seed=11)
    cut = int(len(data) * 0.7)
    train, test = data[:cut], data[cut:]
    copilot = Copilot().fit(train)

    policies = {
        "Contest everything": [True] * len(test),
        "Accept everything": [False] * len(test),
        "Copilot": [copilot.advise(d["reason"], d["amount_usd"], d["evidence"])["action"] == "contest" for d in test],
    }
    base = policies["Contest everything"]
    print(f"Held-out disputes: {len(test)} (trained on {len(train)})\n")
    print("| Policy | Net loss per 100 disputes (USD) | vs contest everything (95% range) | Contested |")
    print("|---|---|---|---|")
    for name, decisions in policies.items():
        lo, hi = bootstrap_gap(test, decisions, base)
        print(f"| {name} | {per_100(test, decisions):,.0f} | {lo:+,.0f} to {hi:+,.0f} | {sum(decisions) / len(test):.0%} |")
