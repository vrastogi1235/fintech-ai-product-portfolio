"""Does knowing about outages help the retry advisor? Same time-split backtest as backtest.py.

Run: python backtest_outage.py
Train on the earlier 70% of failures, score the later 30%. Limit: simulated data, and
the simulator's outages are clean two-hour windows.
"""
from backtest import BASELINE_DELAY, bootstrap_diff, retries_per_1000, value_per_1000
from generate import generate
from model import RetryModel
from model_outage import RetryModelOutage
from outage import flag_outages


def mean_delay(delays):
    chosen = [d for d in delays if d is not None]
    return sum(chosen) / len(chosen) if chosen else 0.0


if __name__ == "__main__":
    rows = generate(200_000, 7)
    flags = flag_outages(rows)
    failed = sorted((r for r in rows if r["status"] == "failed"), key=lambda r: r["ts"])
    for r in failed:
        r["outage"] = flags[r["txn_id"]]
    cut = int(len(failed) * 0.7)
    train, test = failed[:cut], failed[cut:]
    v1, v2 = RetryModel().fit(train), RetryModelOutage().fit(train)

    policies = {f"Fixed {BASELINE_DELAY} min for everything": [BASELINE_DELAY] * len(test),
                "Model without outage flag": [v1.decide(r)["delay_min"] for r in test],
                "Model with outage flag": [v2.decide(r)["delay_min"] for r in test]}
    base, plain, aware = policies.values()
    print(f"Held-out failed attempts: {len(test)} (trained on {len(train)}), {sum(r['outage'] for r in test)} flagged as an outage\n")
    print("| Policy | Recovered INR per 1,000 failures | vs fixed (95% range) | Retries per 1,000 | Average delay chosen (min) |")
    print("|---|---|---|---|---|")
    for name, delays in policies.items():
        lo, hi = bootstrap_diff(test, delays, base)
        print(f"| {name} | {value_per_1000(test, delays):,.0f} | {lo:+,.0f} to {hi:+,.0f} "
              f"| {retries_per_1000(delays):,.0f} | {mean_delay(delays):,.0f} |")
    lo, hi = bootstrap_diff(test, aware, plain)
    print(f"\nWith the flag minus without: {value_per_1000(test, aware) - value_per_1000(test, plain):+,.0f} "
          f"(95% range {lo:+,.0f} to {hi:+,.0f})")

    print("\nDelay chosen for technical failures (average minutes):\n")
    print("| | Flagged as outage | Not flagged |\n|---|---|---|")
    for name, delays in (("Model without flag", plain), ("Model with flag", aware)):
        f = [d for r, d in zip(test, delays) if r["failure_class"] == "technical" and r["outage"] and d is not None]
        n = [d for r, d in zip(test, delays) if r["failure_class"] == "technical" and not r["outage"] and d is not None]
        print(f"| {name} | {mean_delay(f):,.0f} ({len(f)} cases) | {mean_delay(n):,.0f} ({len(n)} cases) |")
