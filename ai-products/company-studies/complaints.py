"""Load, validate and count annotated public complaints about payments companies.

Each record is one public post, review, video, ticket or ruling that someone else wrote. I
paraphrased it in one sentence and gave it themes. The counts describe this sample, which
is not random. Records carry no usernames, quotes or identifying detail, and the validator
rejects any that do.
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

COMPLAINT_THEMES = {
    "settlement_hold", "account_suspension", "refund_delay", "dispute_chargeback", "support_unresponsive",
    "fees_pricing", "payment_failure", "device_hardware", "emi_offer", "integration_api", "fraud_scam",
    "app_bug_ux", "login_kyc", "sandbox_testing", "webhooks", "docs_quality", "plugin_bug",
    "checkout_conversion", "licensing_compliance", "explainer_official", "other",
}
SIGNAL_THEMES = {"product_launch", "partnership", "new_market", "licence", "financials", "regulatory",
                 "hiring", "share_claim", "competitor", "leadership"}
COMPANIES = {"Razorpay", "Pine Labs", "PayPal"}
USER_TYPES = {"merchant", "payer", "buyer", "freelancer", "developer", "investor", "unknown"}

PRIVACY_PATTERNS = {
    "a username": re.compile(r"(?<!\w)u/\w+|(?<!\w)@\w{3,}"),
    "an email address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "a phone number": re.compile(r"(?<!\d)(?:\+?\d[\s-]?){10,}(?!\d)"),
    "a link": re.compile(r"https?://"),
}
DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


def validate_record(r, allowed_themes):
    """Return a list of problems with one record, empty if it is fine."""
    problems = []
    for field in ("id", "company", "source", "date", "url", "themes", "summary"):
        if not r.get(field):
            problems.append(f"missing {field}")
    if problems:
        return problems
    if r["company"] not in COMPANIES:
        problems.append(f"unknown company {r['company']!r}")
    if not DATE.match(r["date"]):
        problems.append(f"bad date {r['date']!r}")
    if not str(r["url"]).startswith("http"):
        problems.append("url is not a link")
    bad = [t for t in r["themes"] if t not in allowed_themes]
    if bad:
        problems.append(f"unknown themes {bad}")
    if r.get("user_type", "unknown") not in USER_TYPES:
        problems.append(f"unknown user_type {r['user_type']!r}")
    for label, pattern in PRIVACY_PATTERNS.items():
        if pattern.search(r["summary"]):
            problems.append(f"summary contains {label}")
    if len(r["summary"].split()) > 60:
        problems.append("summary is too long to be a paraphrase")
    return problems


def load_file(path):
    """Read one research file and tag every record with its company and platform.\n\n    Company files hold one source each, so the record's own source names the platform.\n    """
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    records = []
    for r in data.get("records", []):
        r = dict(r)
        r.setdefault("company", data.get("company"))
        r["platform"] = data.get("platform") or r.get("source") or data.get("company") or Path(path).stem
        records.append(r)
    return data, records


def split_signals(records):
    """Separate complaint records from company-signal records (launches, hiring and so on)."""
    complaints = [r for r in records if not set(r["themes"]) <= SIGNAL_THEMES]
    signals = [r for r in records if set(r["themes"]) <= SIGNAL_THEMES]
    return complaints, signals


def theme_counts(records, company=None):
    """How many records mention each theme. A record with two themes counts in both."""
    c = Counter()
    for r in records:
        if company is None or r["company"] == company:
            c.update(set(r["themes"]))
    return c


def theme_share(records, company):
    rows = [r for r in records if r["company"] == company]
    counts = theme_counts(rows)
    return {t: n / len(rows) for t, n in counts.items()} if rows else {}


def common_themes(records, min_share=0.10):
    """Themes that make up at least min_share of the records for every company, strongest first."""
    shares = {c: theme_share(records, c) for c in COMPANIES if any(r["company"] == c for r in records)}
    if len(shares) < 2:
        return []
    themes = set.intersection(*(set(k for k, v in s.items() if v >= min_share) for s in shares.values()))
    return sorted(themes, key=lambda t: -min(s[t] for s in shares.values()))


def by_quarter(records, company=None):
    out = defaultdict(int)
    for r in records:
        if company is None or r["company"] == company:
            y, m = int(r["date"][:4]), int(r["date"][5:7])
            out[f"{y}-Q{(m - 1) // 3 + 1}"] += 1
    return dict(sorted(out.items()))


def source_mix(records, company=None):
    return Counter(r["platform"] for r in records if company is None or r["company"] == company)
