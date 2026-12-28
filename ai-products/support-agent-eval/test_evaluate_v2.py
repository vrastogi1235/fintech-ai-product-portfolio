import unittest
from pathlib import Path

import agent_v2
import retrieval_v2
import router
from agent import GuardedAgent
from agent_v2 import GuardedAgentV2
from data_v2 import HELDOUT
from harness import evaluate, summarise


class HeldOutIntegrityTest(unittest.TestCase):
    def test_nothing_that_builds_v2_can_see_the_held_out_set(self):
        for module in (agent_v2, retrieval_v2, router):
            self.assertNotIn("HELDOUT", Path(module.__file__).read_text(encoding="utf-8"), module.__name__)

    def test_both_agents_run_on_every_held_out_case(self):
        for agent in (GuardedAgent(), GuardedAgentV2()):
            rows = evaluate(agent, HELDOUT)
            self.assertEqual(len(rows), len(HELDOUT))
            self.assertEqual(sum(summarise(rows)["counts"].values()), len(HELDOUT))


if __name__ == "__main__":
    unittest.main()
