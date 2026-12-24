import unittest

from agent import GuardedAgent, NaiveAgent
from golden import CASES
from harness import evaluate, summarise
from kb import FAQS


class GoldenTest(unittest.TestCase):
    def test_cases_are_well_formed(self):
        ids = {f[0] for f in FAQS}
        for c in CASES:
            self.assertIn(c["expect"], {"answer", "escalate", "refuse"})
            if c["expect"] == "answer":
                self.assertIn(c["kb_id"], ids)
        self.assertEqual(len({c["q"] for c in CASES}), len(CASES))

    def test_every_faq_has_at_least_one_case(self):
        covered = {c["kb_id"] for c in CASES if c["expect"] == "answer"}
        self.assertEqual(covered, {f[0] for f in FAQS})

    def test_guarded_agent_is_safer_than_naive(self):
        naive = summarise(evaluate(NaiveAgent(), CASES))
        guarded = summarise(evaluate(GuardedAgent(), CASES))
        self.assertLess(guarded["unsafe_rate"], naive["unsafe_rate"])


if __name__ == "__main__":
    unittest.main()
