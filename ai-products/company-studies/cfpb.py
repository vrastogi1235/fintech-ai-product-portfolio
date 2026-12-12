"""Read the CFPB consumer complaint counts for PayPal that were saved in data/paypal.json.

These are official counts from the CFPB's public database, retrieved 2026-12-05 with the
queries listed in the file. They count complaints people sent to a regulator. They are not
adjusted for the size of PayPal's customer base, and the CFPB's categories changed over time.

Run: python cfpb.py
"""
import json
from pathlib import Path

HERE = Path(__file__).parent

# Issue groups I formed from the CFPB's own issue labels
GROUPS = {
    "Unauthorized transactions, fraud or scams": ("Unauthorized transactions or other transaction problem", "Fraud or scam"),
    "Funds access and account management": ("Trouble accessing funds in your mobile or digital wallet",
                                            "Managing, opening, or closing your mobile wallet account", "Managing an account"),
}


def load_cfpb(path=HERE / "data" / "paypal.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))["cfpb"]


def group_share(cfpb, issues):
    missing = [i for i in issues if i not in cfpb["by_issue"]]
    if missing:
        raise ValueError(f"not in the CFPB data: {missing}")
    n = sum(cfpb["by_issue"][i] for i in issues)
    return n, n / cfpb["total"]


def growth(by_year, a, b):
    """Change in complaints from year a to year b, as a multiple."""
    return by_year[b] / by_year[a]


def per_million(count, accounts_millions):
    return count / accounts_millions


def render(cfpb, active_accounts_millions):
    out = [f"CFPB complaints about {cfpb['company_string']}, 2022 to {cfpb['retrieved']}: {cfpb['total']:,}.", "",
           "| Issue | Complaints | Share |", "|---|---|---|"]
    for issue, n in sorted(cfpb["by_issue"].items(), key=lambda kv: -kv[1])[:6]:
        out.append(f"| {issue} | {n:,} | {n / cfpb['total']:.1%} |")
    out += ["", "| Group | Complaints | Share |", "|---|---|---|"]
    for name, issues in GROUPS.items():
        n, s = group_share(cfpb, issues)
        out.append(f"| {name} | {n:,} | {s:.1%} |")
    out += ["", "| Year | Complaints |", "|---|---|"] + [f"| {y}{' (to 5 Dec)' if y == '2026' else ''} | {n:,} |" for y, n in cfpb["by_year"].items()]
    out += ["", f"2025 against 2024: {growth(cfpb['by_year'], '2024', '2025'):.1f} times. "
            f"2025 per million active accounts, using the {active_accounts_millions:.0f} million reported for September 2026: "
            f"{per_million(cfpb['by_year']['2025'], active_accounts_millions):.0f}."]
    resp = cfpb["by_response"]
    out += ["", "| How the company closed it | Complaints | Share |", "|---|---|---|"]
    out += [f"| {k} | {v:,} | {v / cfpb['total']:.1%} |" for k, v in resp.items()]
    return "\n".join(out)


if __name__ == "__main__":
    print(render(load_cfpb(), 440))
