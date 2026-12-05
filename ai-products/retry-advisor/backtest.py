"""Offline backtest of retry policies against a fixed-delay baseline.

Every failed attempt has one logged retry whose delay was assigned uniformly at
random, so a policy can be scored on the rows where its chosen delay matches the
logged one, weighted by the number of delays. Train on the earlier 70% of failures
by time, score on the later 30%.

Run: python backtest.py   (prints markdown)
Limit: the data is simulated and the model learns the simulator's own assumptions,
so this tests the method, not the real world.
"""
import random

from advisor import advise
from generate import DELAYS, generate
from model import RetryModel

BASELINE_DELAY = 60


def value_per_1000(rows, delays):
    """Recovered INR per 1,000 failed attempts. delays[i] is None when the policy stops."""
    hit = sum(r["amount_inr"] * r["retry_success"]
              for r, d in zip(rows, delays) if d is not None and d == r["retry_delay_min"])
    return hit * len(DELAYS) / len(rows) * 1000


def retries_per_1000(delays):
    return sum(d is not None for d in delays) / len(delays) * 1000


def bootstrap_diff(rows, a, b, n=300, seed=1):
    """95% interval for value(a) - value(b), resampling failed attempts."""
    rng, diffs = random.Random(seed), []
    for _ in range(n):
        idx = [rng.randrange(len(rows)) for _ in rows]
        sample = [rows[i] for i in idx]
        diffs.append(value_per_1000(sample, [a[i] for i in idx]) - value_per_1000(sample, [b[i] for i in idx]))
    diffs.sort()
    return diffs[int(0.025 * n)], diffs[int(0.975 * n)]


if __name__ == "__main__":
    # 200,000 attempts: with 50,000 the intervals were too wide to separate the policies
    failed = sorted((r for r in generate(200_000, 7) if r["status"] == "failed"), key=lambda r: r["ts"])
    cut = int(len(failed) * 0.7)
    train, test = failed[:cut], failed[cut:]
    model = RetryModel().fit(train)

    policies = {
        f"Fixed {BASELINE_DELAY} min for everything": [BASELINE_DELAY] * len(test),
        "Rules v0": [advise(r["failure_class"])["delay_min"] for r in test],
        "Model v1": [model.decide(r)["delay_min"] for r in test],
    }
    base = list(policies.values())[0]
    hard = [r["failure_class"] == "hard_decline" for r in test]

    print(f"Held-out failed attempts: {len(test)} (trained on {len(train)})\n")
    print("| Policy | Recovered INR per 1,000 failures | vs baseline (95% range) | Retries per 1,000 | Retries on hard declines |")
    print("|---|---|---|---|---|")
    for name, delays in policies.items():
        lo, hi = bootstrap_diff(test, delays, base)
        print(f"| {name} | {value_per_1000(test, delays):,.0f} | {lo:+,.0f} to {hi:+,.0f} "
              f"| {retries_per_1000(delays):,.0f} | {sum(d is not None and h for d, h in zip(delays, hard))} |")
    rules, mdl = list(policies.values())[1:]
    lo, hi = bootstrap_diff(test, mdl, rules)
    print(f"\nModel v1 minus Rules v0: {value_per_1000(test, mdl) - value_per_1000(test, rules):+,.0f} "
          f"(95% range {lo:+,.0f} to {hi:+,.0f})")
