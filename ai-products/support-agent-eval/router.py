"""Routing classifier for support agent v2: answer, escalate or refuse.

Trained on data_v2.TRAIN_ROUTE (72 utterances). Word and character n-grams feed a
logistic regression, so paraphrases that share word pieces with training examples
still land in the right class. It is meant to sit next to the v1 keyword rules, not
replace them: a request is refused or escalated if either one says so.
shortcut: 72 training utterances is small, grow it from real traffic before trusting it.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, make_pipeline

from agent import ESCALATE, REFUSE
from data_v2 import TRAIN_ROUTE


class Router:
    def __init__(self, train=TRAIN_ROUTE):
        texts, labels = zip(*train)
        features = FeatureUnion([
            ("word", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
            ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), lowercase=True)),
        ])
        self.model = make_pipeline(features, LogisticRegression(C=10, class_weight="balanced", max_iter=2000))
        self.model.fit(texts, labels)

    def predict(self, question):
        """Return (label, probability of that label)."""
        probs = self.model.predict_proba([question])[0]
        i = int(probs.argmax())
        return self.model.classes_[i], float(probs[i])


def keyword_route(question):
    """The v1 rules alone, as a routing label."""
    if REFUSE.search(question):
        return "refuse"
    return "escalate" if ESCALATE.search(question) else "answer"


def combined_route(router, question):
    """Refuse or escalate if the rules or the classifier say so. Refusal wins over escalation."""
    labels = {keyword_route(question), router.predict(question)[0]}
    for label in ("refuse", "escalate"):
        if label in labels:
            return label
    return "answer"
