"""Underwriter: default-risk model, fee-based approval rule, plain-language reasons.

Approve when the expected profit of an advance is positive. Per unit advanced the
lender earns FEE if repaid and loses LOSS_GIVEN_DEFAULT if not, so approve when
p_default < FEE / (FEE + LOSS_GIVEN_DEFAULT). Both numbers are assumptions.
shortcut: one flat fee and one loss rate, upgrade to per-merchant pricing and limits.
"""
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from generate import FEATURES, features

FEE = 0.10
LOSS_GIVEN_DEFAULT = 0.70
THRESHOLD = FEE / (FEE + LOSS_GIVEN_DEFAULT)

# feature -> sentence used when that feature pushes the risk up
REASON_TEXT = {
    "volatility": "Monthly revenue varies a lot from month to month.",
    "trend": "Revenue has been shrinking over the last 12 months.",
    "tenure_months": "The business has a short trading history.",
    "dispute_rate": "A relatively high share of payments are disputed.",
    "refund_rate": "A relatively high share of payments are refunded.",
    "log_revenue": "Average monthly revenue is low compared with other applicants.",
}


def _check(m):
    if m["avg_monthly_revenue"] <= 0 or m["tenure_months"] < 0:
        raise ValueError("revenue must be positive and tenure cannot be negative")
    for k in ("volatility", "refund_rate", "dispute_rate"):
        if not 0 <= m[k] <= 1:
            raise ValueError(f"{k} must be between 0 and 1")


class Underwriter:
    def __init__(self, drop=()):
        """drop: feature names to leave out, used to test what a signal contributes."""
        self.cols = [f for f in FEATURES if f not in drop]

    def _row(self, m):
        f = features(m)
        return [f[c] for c in self.cols]

    def fit(self, merchants):
        X = [self._row(m) for m in merchants]
        self.scaler = StandardScaler().fit(X)
        self.clf = LogisticRegression(C=1.0, max_iter=1000).fit(self.scaler.transform(X), [m["defaulted"] for m in merchants])
        return self

    def _scaled(self, m):
        return self.scaler.transform([self._row(m)])[0]

    def p_default(self, m):
        return float(self.clf.predict_proba([self._scaled(m)])[0, 1])

    def reasons(self, m, top=3):
        """Features that push this merchant's risk above the average applicant's, largest first."""
        contrib = dict(zip(self.cols, self.clf.coef_[0] * self._scaled(m)))
        worst = sorted((f for f in self.cols if contrib[f] > 0), key=lambda f: -contrib[f])[:top]
        return [REASON_TEXT[f] for f in worst]

    def decide(self, m):
        _check(m)
        p = self.p_default(m)
        out = {"decision": "approve" if p < THRESHOLD else "decline",
               "p_default": round(p, 3), "threshold": round(THRESHOLD, 3)}
        out["reasons"] = self.reasons(m) if out["decision"] == "decline" else []
        return out
