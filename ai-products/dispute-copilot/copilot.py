"""Dispute copilot: estimate the win chance, compare it with the fee break-even, rank missing evidence.

Fees are Stripe's published US dispute fees (from June 2025). Change them for other markets.
shortcut: staff time is ignored (effort cost 0), add a per-contest cost when it matters.
"""
import math

from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression

from generate import CHECKLIST

FEE_RECEIVED = 15.0   # charged on every dispute, not returned
FEE_COUNTERED = 15.0  # charged on contesting, returned on a win


def breakeven(amount, fee_countered=FEE_COUNTERED):
    """Win probability above which contesting costs less than accepting.

    Accept loses amount + received fee. Contest loses the received fee, and on a
    loss also the amount and the countered fee.
    """
    return fee_countered / (amount + fee_countered)


def _features(reason, evidence, amount):
    f = {"reason": reason, "log_amount": math.log(amount)}
    f.update({f"{reason}|{e}": 1 for e in evidence})
    return f


class Copilot:
    def fit(self, disputes):
        self.vec = DictVectorizer()
        X = self.vec.fit_transform([_features(d["reason"], d["evidence"], d["amount_usd"]) for d in disputes])
        self.clf = LogisticRegression(C=10, max_iter=1000).fit(X, [d["won"] for d in disputes])
        return self

    def p_win(self, reason, evidence, amount):
        X = self.vec.transform([_features(reason, evidence, amount)])
        return float(self.clf.predict_proba(X)[0, 1])

    def advise(self, reason, amount, evidence):
        if reason not in CHECKLIST:
            raise ValueError(f"unknown reason: {reason!r}")
        unknown = set(evidence) - set(CHECKLIST[reason])
        if unknown:
            raise ValueError(f"evidence not on the {reason} checklist: {sorted(unknown)}")
        if amount <= 0:
            raise ValueError("amount must be positive")

        p, need = self.p_win(reason, evidence, amount), breakeven(amount)
        missing = sorted(({"item": e, "p_win_if_added": round(self.p_win(reason, [*evidence, e], amount), 3)}
                          for e in CHECKLIST[reason] if e not in evidence),
                         key=lambda m: -m["p_win_if_added"])
        if p >= need:
            action, why = "contest", f"Win chance {p:.0%} is above the {need:.0%} break-even."
        elif missing and missing[0]["p_win_if_added"] >= need:
            action = "gather_evidence"
            why = (f"Win chance {p:.0%} is below the {need:.0%} break-even, but adding "
                   f"{missing[0]['item']} would lift it to {missing[0]['p_win_if_added']:.0%}. Evidence can be submitted only once.")
        else:
            action, why = "accept", f"Win chance {p:.0%} is below the {need:.0%} break-even, and no single item fixes that."
        return {"action": action, "p_win": round(p, 3), "breakeven": round(need, 3),
                "missing": missing[:3], "reason": why}
