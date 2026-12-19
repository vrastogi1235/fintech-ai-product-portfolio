import unittest

from fastapi.testclient import TestClient

from api import app

GOOD = {"tenure_months": 36, "avg_monthly_revenue": 12000, "volatility": 0.15, "trend": 0.2,
        "refund_rate": 0.02, "dispute_rate": 0.001}


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_demo_page_has_the_notice(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("Synthetic data only", r.text)

    def test_decide_returns_a_decision(self):
        r = self.client.post("/decide", json=GOOD)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["decision"], "approve")

    def test_region_is_not_accepted_as_an_input_that_matters(self):
        a = self.client.post("/decide", json=GOOD).json()
        b = self.client.post("/decide", json=dict(GOOD, region="non_metro")).json()
        self.assertEqual(a, b)

    def test_bad_input_is_422(self):
        for body in (dict(GOOD, avg_monthly_revenue=0), dict(GOOD, volatility=2), {"tenure_months": 3}):
            self.assertEqual(self.client.post("/decide", json=body).status_code, 422, body)


if __name__ == "__main__":
    unittest.main()
