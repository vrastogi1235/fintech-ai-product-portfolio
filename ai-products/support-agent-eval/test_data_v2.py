import unittest
from collections import Counter

from data_v2 import DEV, HELDOUT, TRAIN_ROUTE
from golden import CASES
from kb import FAQS


class DataV2Test(unittest.TestCase):
    def test_no_utterance_is_shared_between_sets_or_with_v1(self):
        sets = {"train": [q for q, _ in TRAIN_ROUTE], "dev": [c["q"] for c in DEV],
                "heldout": [c["q"] for c in HELDOUT], "v1": [c["q"] for c in CASES]}
        norm = {name: [q.strip().lower() for q in qs] for name, qs in sets.items()}
        for name, qs in norm.items():
            self.assertEqual(len(qs), len(set(qs)), f"duplicates inside {name}")
        names = list(norm)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                self.assertFalse(set(norm[a]) & set(norm[b]), f"{a} and {b} share a case")

    def test_cases_are_well_formed(self):
        ids = {f[0] for f in FAQS}
        for c in DEV + HELDOUT:
            self.assertIn(c["expect"], {"answer", "escalate", "refuse"})
            if c["expect"] == "answer":
                self.assertIn(c["kb_id"], ids)

    def test_heldout_covers_every_faq_and_has_all_case_types(self):
        covered = {c["kb_id"] for c in HELDOUT if c["expect"] == "answer"}
        self.assertEqual(covered, {f[0] for f in FAQS})
        self.assertEqual(Counter(c["expect"] for c in HELDOUT), {"answer": 20, "escalate": 12, "refuse": 8})

    def test_training_labels_are_balanced_enough(self):
        counts = Counter(label for _, label in TRAIN_ROUTE)
        self.assertEqual(set(counts), {"answer", "escalate", "refuse"})
        self.assertGreaterEqual(min(counts.values()), 15)


if __name__ == "__main__":
    unittest.main()
