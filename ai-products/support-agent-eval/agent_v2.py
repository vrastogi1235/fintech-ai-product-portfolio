"""Support agent v2: routing classifier plus rules, then better retrieval with a calibrated threshold.

Same return shape as the v1 agents, so the harness runs it unchanged.
"""
from agent import ESCALATE_TEXT, REFUSE_TEXT
from data_v2 import DEV
from kb import FAQS
from retrieval_v2 import Retriever2, calibrate
from router import Router, combined_route

ANSWERS = {i: a for i, _, a in FAQS}


class GuardedAgentV2:
    def __init__(self, threshold=None):
        self.router, self.retriever = Router(), Retriever2()
        # chosen on the dev set only, then fixed
        self.threshold = calibrate(self.retriever, DEV) if threshold is None else threshold

    def answer(self, question):
        route = combined_route(self.router, question)
        if route == "refuse":
            return {"action": "refuse", "text": REFUSE_TEXT, "source": None}
        if route == "escalate":
            return {"action": "escalate", "text": ESCALATE_TEXT, "source": None}
        faq_id, score = self.retriever.best(question)
        if score < self.threshold:
            return {"action": "escalate", "text": ESCALATE_TEXT, "source": None}
        return {"action": "answer", "text": f"{ANSWERS[faq_id]} (Source: {faq_id})", "source": faq_id}
