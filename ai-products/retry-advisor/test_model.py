import unittest

from fastapi.testclient import TestClient

from api import app, get_model
from generate import generate
from model import RetryModel


def payment(cls, rail="card", amount=500.0, hour=12):
    return {"failure_class": cls, "rail": rail, "amount_inr": amount, "hour": hour}


class ModelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        failed = [r for r in generate(50_000, 7) if r["status"] == "failed"]
        cls.model = RetryModel().fit(failed)

    def test_stops_on_hard_declines(self):
        self.assertEqual(self.model.decide(payment("hard_decline"))["action"], "stop")

    def test_waits_a_day_for_insufficient_funds(self):
        self.assertEqual(self.model.decide(payment("insufficient_funds"))["delay_min"], 1440)

    def test_waits_for_technical_failures(self):
        self.assertGreaterEqual(self.model.decide(payment("technical"))["delay_min"], 60)

    def test_unknown_class_is_rejected(self):
        with self.assertRaises(ValueError):
            self.model.decide(payment("made_up"))


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_advise_returns_a_decision(self):
        r = self.client.post("/advise", json=payment("soft_decline"))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(set(r.json()), {"action", "delay_min", "p_recovery", "reason"})

    def test_bad_input_is_422(self):
        self.assertEqual(self.client.post("/advise", json=payment("made_up")).status_code, 422)
        self.assertEqual(self.client.post("/advise", json=payment("technical", rail="cash")).status_code, 422)
        self.assertEqual(self.client.post("/advise", json=payment("technical", amount=-1)).status_code, 422)


if __name__ == "__main__":
    unittest.main()
