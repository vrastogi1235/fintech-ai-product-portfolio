"""Print the evidence tables for one company's dataset as markdown.

Run: python report.py razorpay        (reads data/razorpay.json)
Counts describe a non-random sample of public posts. They are not complaint rates.
"""
import sys
from collections import Counter
from pathlib import Path

from complaints import by_quarter, load_file, split_signals, theme_counts

HERE = Path(__file__).parent

# Themes grouped by what the complainant is trying to do or get back
CLUSTERS = {
    "Merchant money held or account blocked": ({"settlement_hold", "account_suspension"}, None),
    "Payer money not back": ({"refund_delay", "payment_failure"}, {"payer", "buyer"}),
    "Nobody to ask": ({"support_unresponsive"}, None),
}


def cluster_count(records, themes, user_types=None):
    return sum(1 for r in records
               if set(r["themes"]) & themes and (user_types is None or r.get("user_type", "unknown") in user_types))


def pct(n, total):
    return f"{n / total:.0%}" if total else "n/a"


def tables(records, company):
    rows = [r for r in records if r["company"] == company]
    n = len(rows)
    out = [f"Sample: {n} public posts about {company}, dated {min(r['date'] for r in rows)} to {max(r['date'] for r in rows)}.", ""]
    out += ["| Theme | Posts | Share of sample |", "|---|---|---|"]
    out += [f"| {t} | {c} | {pct(c, n)} |" for t, c in theme_counts(rows).most_common()]
    out += ["", "| Cluster | Posts | Share of sample |", "|---|---|---|"]
    out += [f"| {name} | {cluster_count(rows, themes, who)} | {pct(cluster_count(rows, themes, who), n)} |"
            for name, (themes, who) in CLUSTERS.items()]
    out += ["", "| Who is writing | Posts |", "|---|---|"]
    out += [f"| {u} | {c} |" for u, c in Counter(r.get("user_type", "unknown") for r in rows).most_common()]
    out += ["", "| Quarter | Posts |", "|---|---|"]
    out += [f"| {q} | {c} |" for q, c in by_quarter(rows).items()]
    return "\n".join(out)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "razorpay"
    data, records = load_file(HERE / "data" / f"{name}.json")
    complaints, _ = split_signals(records)
    print(tables(complaints, data["company"]))
