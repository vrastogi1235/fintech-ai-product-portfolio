"""Backtest approval policies and check how they treat the two regions.

Train on the first 70% of merchants, score the rest. Each approved merchant gets an
advance equal to one month of average revenue. Profit per advance: FEE x advance if
repaid, minus LOSS_GIVEN_DEFAULT x advance if the merchant defaults.
Limits: simulated data. The fairness table is a screening aid, not a legal test.

Run: python backtest.py
"""
import random

from generate import generate
from underwriter import FEE, LOSS_GIVEN_DEFAULT, Underwriter


def profit(m):
    a = m["avg_monthly_revenue"]
    return -LOSS_GIVEN_DEFAULT * a if m["defaulted"] else FEE * a


def total_profit(merchants, approved):
    return sum(profit(m) for m, ok in zip(merchants, approved) if ok)


def bootstrap_gap(merchants, a, b, n=300, seed=1):
    """95% interval for profit(a) - profit(b) per 100 applicants."""
    rng, gaps = random.Random(seed), []
    for _ in range(n):
        idx = [rng.randrange(len(merchants)) for _ in merchants]
        s = [merchants[i] for i in idx]
        gaps.append((total_profit(s, [a[i] for i in idx]) - total_profit(s, [b[i] for i in idx])) / len(s) * 100)
    gaps.sort()
    return gaps[int(0.025 * n)], gaps[int(0.975 * n)]


def region_stats(merchants, approved, region):
    rs = [(m, ok) for m, ok in zip(merchants, approved) if m["region"] == region]
    taken = [m for m, ok in rs if ok]
    return (len(taken) / len(rs), sum(m["defaulted"] for m in taken) / len(taken) if taken else 0.0)


if __name__ == "__main__":
    data = generate(20_000, seed=21)
    cut = int(len(data) * 0.7)
    train, test = data[:cut], data[cut:]
    full = Underwriter().fit(train)
    no_vol = Underwriter(drop=("volatility",)).fit(train)

    policies = {
        "Approve everyone": [True] * len(test),
        "Simple rule (12+ months, revenue 5,000+)": [m["tenure_months"] >= 12 and m["avg_monthly_revenue"] >= 5000 for m in test],
        "Underwriter": [full.decide(m)["decision"] == "approve" for m in test],
        "Underwriter without volatility": [no_vol.decide(m)["decision"] == "approve" for m in test],
    }
    base = policies["Simple rule (12+ months, revenue 5,000+)"]
    print(f"Held-out merchants: {len(test)} (trained on {len(train)})\n")
    print("| Policy | Approved | Default rate of approved | Profit per 100 applicants | vs simple rule (95% range) |")
    print("|---|---|---|---|---|")
    for name, ok in policies.items():
        taken = [m for m, k in zip(test, ok) if k]
        lo, hi = bootstrap_gap(test, ok, base)
        print(f"| {name} | {len(taken) / len(test):.0%} | {sum(m['defaulted'] for m in taken) / len(taken):.1%} "
              f"| {total_profit(test, ok) / len(test) * 100:,.0f} | {lo:+,.0f} to {hi:+,.0f} |")

    print("\n| Policy | Approval rate, metro | Approval rate, non-metro | Ratio | Default rate of approved, metro | non-metro |")
    print("|---|---|---|---|---|---|")
    for name, ok in policies.items():
        (am, dm), (an, dn) = region_stats(test, ok, "metro"), region_stats(test, ok, "non_metro")
        print(f"| {name} | {am:.0%} | {an:.0%} | {an / am:.2f} | {dm:.1%} | {dn:.1%} |")
