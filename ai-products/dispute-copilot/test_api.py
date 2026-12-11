import unittest

from fastapi.testclient import TestClient

from api import app
from generate import CHECKLIST


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_demo_page_has_the_synthetic_notice(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("Synthetic data only", r.text)

    def test_schema_lists_every_reason(self):
        self.assertEqual(set(self.client.get("/schema").json()), set(CHECKLIST))

    def test_advise_works_for_every_reason(self):
        for reason in CHECKLIST:
            r = self.client.post("/advise", json={"reason": reason, "amount_usd": 75, "evidence": []})
            self.assertEqual(r.status_code, 200, reason)
            self.assertIn(r.json()["action"], {"contest", "accept", "gather_evidence"})

    def test_bad_input_is_422(self):
        for body in ({"reason": "made_up", "amount_usd": 50},
                     {"reason": "fraud", "amount_usd": 0},
                     {"reason": "fraud", "amount_usd": 50, "evidence": ["receipts"]}):
            self.assertEqual(self.client.post("/advise", json=body).status_code, 422, body)


if __name__ == "__main__":
    unittest.main()
