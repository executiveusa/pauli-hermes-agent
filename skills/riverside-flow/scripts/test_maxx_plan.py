"""Focused standard-library tests: python -m unittest discover -s skills/riverside-flow/scripts -p test_maxx_plan.py"""
import copy
import json
from pathlib import Path
import unittest
from maxx_plan import plan

class MaxxPlanTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).resolve().parents[1] / "examples" /
                                "maxx-intake.synthetic.json").read_text(encoding="utf-8"))

    def test_deterministic_and_no_external_authority(self):
        result = plan(self.data)
        self.assertEqual(result, plan(copy.deepcopy(self.data)))
        for key in ("publish_authorized", "send_authorized", "spend_authorized"):
            self.assertIs(result[key], False)
        self.assertEqual(result["status"], "planned_only")
        self.assertEqual(len(result["tasks"]), 7)
        self.assertEqual(result["tasks"][5]["role"], "human")
        self.assertEqual(result["tasks"][5]["depends_on"], [result["tasks"][4]["task_id"]])

    def test_tenant_changes_plan_id(self):
        other = dict(self.data, tenant_id="other-tenant")
        self.assertNotEqual(plan(self.data)["plan_id"], plan(other)["plan_id"])

    def test_rejects_missing_consent_sensitive_data_and_budget(self):
        for change in ({"participants_consented": False}, {"rights_confirmed": False},
                       {"processing_authorized": False}, {"sensitive_material": True},
                       {"sensitive_material": None}, {"estimated_cost_cents": 25001},
                       {"budget_cents": 25001}, {"budget_cents": True},
                       {"cta": "patient_referral"}, {"tenant_id": "../other"},
                       {"segments": []}, {"segments": [{"start_ms": 4, "end_ms": 1}]},
                       {"segments": [{"start_ms": 0, "end_ms": 10, "text": "private"}]},
                       {"secret": "not-allowed"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                plan(dict(self.data, **change))

    def test_missing_field(self):
        del self.data["consent_receipt_id"]
        with self.assertRaises(ValueError):
            plan(self.data)

if __name__ == "__main__":
    unittest.main()
