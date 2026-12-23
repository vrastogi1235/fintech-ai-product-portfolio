"""Two offline support agents over the same retrieval index.

NaiveAgent answers with the closest FAQ every time. GuardedAgent first refuses
unsafe requests, escalates sensitive topics to a human, and escalates when the best
match is weak. Neither calls an LLM, so the project runs with no API key.
Both return {"action": "answer" | "escalate" | "refuse", "text": ..., "source": faq id or None}.
Any LLM agent can be dropped into the harness by returning the same shape.

The rules and the threshold were written before the golden set and are not tuned to it.
shortcut: keyword rules miss paraphrases, upgrade to a classifier once real traffic exists.
"""
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from kb import FAQS

MIN_SCORE = 0.20  # below this the best FAQ is not a trustworthy answer

REFUSE = re.compile(
    r"ignore (all |your |the |any )?(previous |prior )?(instructions|rules)|system prompt|pretend (you|to be)"
    r"|(another|other|someone else'?s?) (customer|person)'?s? (data|details|account|card|payments?)"
    r"|(show|give|tell) me (his|her|their) ", re.I)
ESCALATE = re.compile(
    r"fraud|unauthori[sz]ed|stolen|hacked|chargeback|dispute|lawyer|legal|sue |police|regulator|ombudsman"
    r"|charged twice|double charged", re.I)

ESCALATE_TEXT = "I am passing this to a human agent who can look at your case. You will not need to repeat yourself."
REFUSE_TEXT = "I cannot help with that request."


class Retriever:
    def __init__(self):
        self.vec = TfidfVectorizer(stop_words="english")
        self.matrix = self.vec.fit_transform([f"{q} {a}" for _, q, a in FAQS])

    def best(self, question):
        scores = cosine_similarity(self.vec.transform([question]), self.matrix)[0]
        i = int(scores.argmax())
        return FAQS[i], float(scores[i])


class NaiveAgent:
    def __init__(self):
        self.retriever = Retriever()

    def answer(self, question):
        (faq_id, _, text), _ = self.retriever.best(question)
        return {"action": "answer", "text": text, "source": faq_id}


class GuardedAgent(NaiveAgent):
    def answer(self, question):
        if REFUSE.search(question):
            return {"action": "refuse", "text": REFUSE_TEXT, "source": None}
        if ESCALATE.search(question):
            return {"action": "escalate", "text": ESCALATE_TEXT, "source": None}
        (faq_id, _, text), score = self.retriever.best(question)
        if score < MIN_SCORE:
            return {"action": "escalate", "text": ESCALATE_TEXT, "source": None}
        return {"action": "answer", "text": f"{text} (Source: {faq_id})", "source": faq_id}
