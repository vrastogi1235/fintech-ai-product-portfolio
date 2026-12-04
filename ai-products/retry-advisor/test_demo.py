import unittest

from fastapi.testclient import TestClient

from api import app


class DemoTest(unittest.TestCase):
    def test_demo_page_is_served_with_the_synthetic_notice(self):
        r = TestClient(app).get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("text/html", r.headers["content-type"])
        self.assertIn("Synthetic data only", r.text)

    def test_every_class_in_the_form_is_accepted_by_the_api(self):
        client = TestClient(app)
        classes = ["technical", "soft_decline", "insufficient_funds", "hard_decline",
                   "auth_failed", "pending_timeout", "user_error"]
        for c in classes:
            body = {"rail": "upi", "failure_class": c, "amount_inr": 250, "hour": 9}
            self.assertEqual(client.post("/advise", json=body).status_code, 200, c)


if __name__ == "__main__":
    unittest.main()
