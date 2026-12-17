"""Synthetic small merchants with payment-history features and a repayment outcome.

Everything is invented: the feature distributions and the default odds are
assumptions. Region is never used in the default odds. It only shifts
volatility, so a model that ignores region can still treat regions differently.
That is deliberate: it gives the fairness check something to find.
"""
import math
import random

FEATURES = ["tenure_months", "log_revenue", "volatility", "trend", "refund_rate", "dispute_rate"]


def default_probability(m):
    z = (-1.9 + 4.0 * (m["volatility"] - 0.3) - 2.5 * m["trend"] + 18 * m["dispute_rate"]
         + 6 * m["refund_rate"] - 0.03 * min(m["tenure_months"], 36)
         - 0.15 * (math.log(m["avg_monthly_revenue"]) - math.log(8000)))
    return 1 / (1 + math.exp(-z))


def generate(n=20_000, seed=21):
    rng = random.Random(seed)
    rows = []
    for i in range(n):
        region = "metro" if rng.random() < 0.55 else "non_metro"
        m = {"id": f"M{i:05d}", "region": region,
             "tenure_months": int(min(60, 3 + rng.expovariate(1 / 20))),
             "avg_monthly_revenue": round(math.exp(rng.gauss(math.log(8000), 0.8)), 2),
             "volatility": round(min(0.9, max(0.05, rng.gauss(0.30, 0.10) + (0.06 if region == "non_metro" else 0))), 3),
             "trend": round(rng.gauss(0.05, 0.15), 3),
             "refund_rate": round(min(0.2, max(0.0, rng.gauss(0.03, 0.015))), 4),
             "dispute_rate": round(min(0.05, max(0.0, rng.gauss(0.005, 0.003))), 4)}
        m["defaulted"] = int(rng.random() < default_probability(m))
        rows.append(m)
    return rows


def features(m):
    return {"tenure_months": m["tenure_months"], "log_revenue": math.log(m["avg_monthly_revenue"]),
            "volatility": m["volatility"], "trend": m["trend"],
            "refund_rate": m["refund_rate"], "dispute_rate": m["dispute_rate"]}


if __name__ == "__main__":
    rows = generate()
    print(f"{len(rows)} merchants, default rate {sum(r['defaulted'] for r in rows) / len(rows):.1%}")
