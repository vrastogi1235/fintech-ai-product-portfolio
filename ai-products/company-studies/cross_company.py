"""Combine every dataset in data/ and compare the companies, source by source.

Run: python cross_company.py
Sources differ in who writes (Reddit skews to small merchants, review sites to the angry, app
stores to app users), so the useful comparison is the same source across companies, not the
raw totals. Counts describe non-random samples, not complaint rates.
"""
from collections import Counter
from pathlib import Path

from complaints import COMPANIES, common_themes, load_file, split_signals, theme_share
from report import pct, tables

HERE = Path(__file__).parent
MONEY_STUCK = {"settlement_hold", "account_suspension", "refund_delay", "payment_failure"}


def load_all(data_dir=HERE / "data"):
    records = []
    for path in sorted(Path(data_dir).glob("*.json")):
        records += load_file(path)[1]
    return split_signals(records)[0]


def share(rows, themes):
    return sum(1 for r in rows if set(r["themes"]) & themes) / len(rows) if rows else 0.0


def platform_matrix(records):
    """One row per source and company: sample size, how often support is the complaint, how often money is stuck."""
    out = ["| Source | Company | Posts | Support not helping | Money held, refund or payment stuck |", "|---|---|---|---|---|"]
    for platform in sorted({r["platform"] for r in records}):
        for company in sorted(COMPANIES):
            rows = [r for r in records if r["platform"] == platform and r["company"] == company]
            if rows:
                out.append(f"| {platform} | {company} | {len(rows)} | {share(rows, {'support_unresponsive'}):.0%} | {share(rows, MONEY_STUCK):.0%} |")
    return "\n".join(out)


def summary(records):
    parts = []
    for company in sorted(COMPANIES):
        rows = [r for r in records if r["company"] == company]
        if rows:
            mix = ", ".join(f"{p} {n}" for p, n in Counter(r["platform"] for r in rows).most_common())
            parts += [f"## {company}", "", f"Sources: {mix}", "", tables(records, company), ""]
    parts += ["## Same source, different companies", "", platform_matrix(records), "",
              f"Themes that make up at least 15% of the posts for every company: {', '.join(common_themes(records, 0.15)) or 'none'}", ""]
    return "\n".join(parts)


if __name__ == "__main__":
    print(summary(load_all()))
