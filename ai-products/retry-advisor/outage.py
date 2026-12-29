"""Spot issuer outages from the attempts seen so far, with no look-ahead.

An issuer looks down just before an attempt when, in the last window_min minutes,
it had at least min_fails failures and its failure rate was at least `lift` times
the overall rate so far. The flag for an attempt uses only earlier attempts, so
it could be computed live.
shortcut: fixed thresholds picked before looking at results, tune them on real traffic.
"""
from collections import defaultdict, deque
from datetime import datetime, timedelta


def flag_outages(rows, window_min=30, min_fails=5, lift=3.0):
    """Return {txn_id: True if the attempt's issuer looked down just before it}."""
    window = timedelta(minutes=window_min)
    recent = defaultdict(deque)  # issuer -> deque of (time, failed)
    seen = failed_total = 0
    flags = {}
    for r in sorted(rows, key=lambda r: r["ts"]):
        t = datetime.fromisoformat(r["ts"])
        q = recent[r["issuer"]]
        while q and t - q[0][0] > window:
            q.popleft()
        fails = sum(f for _, f in q)
        base = (failed_total + 8) / (seen + 100)  # smoothed toward 8% until there is data
        flags[r["txn_id"]] = len(q) > 0 and fails >= min_fails and fails / len(q) >= lift * base
        failed = r["status"] == "failed"
        q.append((t, failed))
        seen += 1
        failed_total += failed
    return flags


def in_outage(windows, issuer, t, hours=2):
    return any(w <= t < w + timedelta(hours=hours) for w in windows[issuer])
