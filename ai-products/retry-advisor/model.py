"""Retry advisor v1: a logistic regression scores every retry delay for a failed payment.

Trained on the logged retries, whose delays were assigned at random, so the
model can answer "what if we had waited longer". It decides the delay and
whether to stop. The action label and the reason come from advisor.RULES.
shortcut: plain argmax of predicted recovery, no cost for waiting longer, add one if
a slower retry should be penalised. The simulator has no hour effect, so hour is unused.
"""
import math

from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression

from advisor import RULES
from generate import DELAYS

STOP_BELOW = 0.05  # predicted recovery under this means a retry is not worth it


def _features(row, delay):
    return {"cls_delay": f"{row['failure_class']}|{delay}", "rail": row["rail"],
            "log_amount": math.log(row["amount_inr"])}


class RetryModel:
    features = staticmethod(_features)  # subclasses can add inputs, see model_outage.py

    def fit(self, failed_rows):
        self.vec = DictVectorizer()
        X = self.vec.fit_transform([self.features(r, r["retry_delay_min"]) for r in failed_rows])
        # C=10: the default C=1 shrinks rare classes toward the average and let hard declines pass the stop test
        self.clf = LogisticRegression(C=10, max_iter=1000).fit(X, [r["retry_success"] for r in failed_rows])
        return self

    def scores(self, row):
        """Predicted recovery probability for each candidate delay."""
        X = self.vec.transform([self.features(row, d) for d in DELAYS])
        return dict(zip(DELAYS, self.clf.predict_proba(X)[:, 1]))

    def decide(self, row):
        if row["failure_class"] not in RULES:
            raise ValueError(f"unknown failure class: {row['failure_class']!r}")
        scores = self.scores(row)
        delay = max(scores, key=scores.get)
        p = float(scores[delay])
        if p < STOP_BELOW:
            return {"action": "stop", "delay_min": None, "p_recovery": round(p, 3),
                    "reason": f"Predicted recovery is {p:.0%} at best, so a retry is not worth the cost."}
        action, _, reason = RULES[row["failure_class"]]
        return {"action": action, "delay_min": delay, "p_recovery": round(p, 3), "reason": reason}
