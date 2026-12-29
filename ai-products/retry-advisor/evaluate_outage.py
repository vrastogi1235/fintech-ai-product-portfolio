"""How well does the outage detector find the simulator's known outages?

Run: python evaluate_outage.py
Thresholds were fixed in outage.py before this was run.
"""
from datetime import datetime

from generate import generate
from outage import flag_outages, in_outage

if __name__ == "__main__":
    rows, windows = generate(200_000, 7, with_windows=True)
    flags = flag_outages(rows)
    tp = fp = fn = tn = 0
    for r in rows:
        truth = in_outage(windows, r["issuer"], datetime.fromisoformat(r["ts"]))
        flag = flags[r["txn_id"]]
        tp += truth and flag
        fp += flag and not truth
        fn += truth and not flag
        tn += not truth and not flag
    failed = [r for r in rows if r["status"] == "failed"]
    in_out = [r for r in failed if in_outage(windows, r["issuer"], datetime.fromisoformat(r["ts"]))]
    print(f"{len(rows):,} attempts, {sum(len(w) for w in windows.values())} outage windows of 2 hours")
    print(f"\n| | Count |\n|---|---|\n| Attempts inside an outage | {tp + fn:,} |\n| Of those, flagged | {tp:,} ({tp / (tp + fn):.0%}) |")
    print(f"| Attempts outside an outage | {fp + tn:,} |\n| Of those, wrongly flagged | {fp:,} ({fp / (fp + tn):.2%}) |")
    print(f"| Precision of a flag | {tp / (tp + fp):.0%} |")
    print(f"\nFailed attempts: {len(failed):,}. Of these, {len(in_out):,} ({len(in_out) / len(failed):.0%}) happened inside an outage "
          f"and {sum(flags[r['txn_id']] for r in in_out):,} of those were flagged.")
