"""Synthetic card disputes with the evidence on hand and the outcome.

Everything here is invented: the reason mix, how often each evidence item is
present, and the win odds. The checklists are illustrative, not card network rules.
Every dispute is treated as contested, so every outcome is observed.
"""
import math
import random

# reason -> {evidence item: win-probability lift when present}; each reason sums to 0.45
CHECKLIST = {
    "fraud": {"customer_identity_match": 0.20, "delivery_proof": 0.12,
              "prior_undisputed_orders": 0.08, "device_ip_match": 0.05},
    "not_received": {"tracking_delivered": 0.25, "delivery_address_match": 0.12,
                     "customer_messages": 0.08},
    "not_as_described": {"product_description": 0.18, "customer_messages": 0.15,
                         "refund_policy": 0.12},
    "duplicate": {"separate_order_records": 0.30, "receipts": 0.15},
    "credit_not_processed": {"refund_issued_proof": 0.25, "refund_policy": 0.12,
                             "customer_messages": 0.08},
    "subscription_canceled": {"cancellation_policy": 0.20, "usage_logs": 0.15,
                              "signed_terms": 0.10},
}
BASE_WIN = {"fraud": 0.10, "not_received": 0.15, "not_as_described": 0.10,
            "duplicate": 0.20, "credit_not_processed": 0.15, "subscription_canceled": 0.15}
REASON_MIX = {"fraud": 0.35, "not_received": 0.20, "not_as_described": 0.15,
              "duplicate": 0.08, "credit_not_processed": 0.10, "subscription_canceled": 0.12}


def win_probability(reason, evidence):
    return BASE_WIN[reason] + sum(CHECKLIST[reason][e] for e in evidence if e in CHECKLIST[reason])


def generate(n=20_000, seed=11):
    rng = random.Random(seed)
    rows = []
    for i in range(n):
        reason = rng.choices(list(REASON_MIX), list(REASON_MIX.values()))[0]
        evidence = sorted(e for e in CHECKLIST[reason] if rng.random() < 0.5)
        rows.append({"id": f"D{i:05d}", "reason": reason,
                     "amount_usd": round(math.exp(rng.gauss(4.1, 1.0)), 2),  # median about $60
                     "evidence": evidence,
                     "won": int(rng.random() < win_probability(reason, evidence))})
    return rows


if __name__ == "__main__":
    rows = generate()
    print(f"{len(rows)} disputes, win rate {sum(r['won'] for r in rows) / len(rows):.1%}")
