"""Retrieval for support agent v2: word and character n-gram matching over each FAQ
plus its alternative questions, and a confidence threshold chosen on the dev set.
"""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.pipeline import FeatureUnion

from kb import FAQS
from kb_alt import ALT_QUESTIONS


class Retriever2:
    def __init__(self):
        docs = [f"{q} {' '.join(ALT_QUESTIONS[i])} {a}" for i, q, a in FAQS]
        self.vec = FeatureUnion([
            ("word", TfidfVectorizer(stop_words="english")),
            ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))),
        ])
        self.matrix = self.vec.fit_transform(docs)

    def best(self, question):
        scores = cosine_similarity(self.vec.transform([question]), self.matrix)[0]
        i = int(scores.argmax())
        return FAQS[i][0], float(scores[i])


def calibrate(retriever, cases, grid=None):
    """Pick the threshold that best separates right answers from everything else.

    An answerable case counts as right if the top match is the correct entry and
    scores at least t. A case that must not be answered counts as right if its top
    score is below t. Ties go to the lower threshold.
    """
    grid = grid if grid is not None else np.arange(0.05, 0.80, 0.01)
    scored = [(c, *retriever.best(c["q"])) for c in cases]

    def right(t):
        return sum((fid == c["kb_id"] and s >= t) if c["expect"] == "answer" else s < t
                   for c, fid, s in scored)

    return float(max(grid, key=lambda t: (right(t), -t)))
