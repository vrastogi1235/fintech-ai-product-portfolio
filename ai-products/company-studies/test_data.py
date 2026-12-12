import json
import unittest
from pathlib import Path

from complaints import COMPLAINT_THEMES, SIGNAL_THEMES, load_file, validate_record
from report import CLUSTERS, cluster_count, tables

DATA = sorted((Path(__file__).parent / "data").glob("*.json"))
ALLOWED = COMPLAINT_THEMES | SIGNAL_THEMES


def rec(i, themes, user="payer"):
    return {"id": i, "company": "Razorpay", "source": "reddit", "platform": "reddit", "date": "2026-02-01",
            "url": "https://example.com", "themes": themes, "user_type": user, "summary": "A neutral paraphrase."}


class DataFilesTest(unittest.TestCase):
    def test_there_is_data_and_every_record_passes_the_privacy_and_structure_checks(self):
        self.assertTrue(DATA)
        for path in DATA:
            _, records = load_file(path)
            self.assertTrue(records or "cfpb" in json.loads(path.read_text(encoding="utf-8")), path.name)
            ids = [r["id"] for r in records]
            self.assertEqual(len(ids), len(set(ids)), f"duplicate ids in {path.name}")
            for r in records:
                self.assertEqual(validate_record(r, ALLOWED), [], f"{path.name} {r['id']}")

    def test_every_fact_has_a_source_and_a_verified_flag(self):
        for path in DATA:
            for f in json.loads(path.read_text(encoding="utf-8")).get("facts", []):
                self.assertIn("verified", f, path.name)
                if f.get("verified"):
                    self.assertTrue(f.get("source_url", "").startswith("http"), f"{path.name}: {f['claim']}")


class ReportTest(unittest.TestCase):
    def test_a_cluster_can_be_limited_to_who_is_writing(self):
        rows = [rec("1", ["refund_delay"]), rec("2", ["refund_delay"], user="merchant"), rec("3", ["settlement_hold"])]
        themes, who = CLUSTERS["Payer money not back"]
        self.assertEqual(cluster_count(rows, themes, who), 1)
        self.assertEqual(cluster_count(rows, {"settlement_hold"}), 1)

    def test_tables_report_the_sample_size_and_each_section(self):
        text = tables([rec("1", ["refund_delay"]), rec("2", ["other"])], "Razorpay")
        self.assertIn("Sample: 2 public posts about Razorpay", text)
        for heading in ("| Theme |", "| Cluster |", "| Who is writing |", "| Quarter |"):
            self.assertIn(heading, text)


if __name__ == "__main__":
    unittest.main()
