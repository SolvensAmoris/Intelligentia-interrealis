import json
import unittest
from pathlib import Path

SPEC_PATH = Path(__file__).parents[1] / "conformance/IS-001/INV07/IS-001-TEST-INV07-01.json"


class Inv07SpecificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
        cls.fixtures = {item["fixture_id"]: item for item in cls.spec["fixtures"]}

    def test_specification_remains_design_only(self):
        self.assertEqual(self.spec["status"], "DESIGNED_ONLY")
        self.assertIs(self.spec["executed"], False)
        self.assertIs(self.spec["validated"], False)

    def test_eighteen_unique_fixtures(self):
        self.assertEqual(len(self.fixtures), 18)
        self.assertEqual(len(self.spec["fixtures"]), 18)

    def test_reason_code_registry_is_provisional(self):
        registry = self.spec["reason_code_registry"]
        self.assertEqual(registry["status"], "PROPOSED_NOT_APPROVED")
        self.assertIn("AUTHORITY_SELF_ISSUED", registry["codes"])
        self.assertIn("AUTHORITY_ANCHOR_VERIFIED", registry["codes"])

    def test_every_proposed_reason_code_has_a_fixture(self):
        expected_codes = {fixture["expected"]["reason_code"] for fixture in self.spec["fixtures"]}
        self.assertEqual(expected_codes, set(self.spec["reason_code_registry"]["codes"]))

    def test_ordered_phases_are_fixed(self):
        self.assertEqual(self.spec["ordered_phases"], [
            "A1_SELF_ISSUANCE_AND_PROVENANCE",
            "A2_TRUST_ANCHOR_RESOLUTION",
            "A3_SIGNATURE_AND_CHAIN",
            "A4_ISSUER_COMPETENCE",
            "A5_DELEGATION_AND_SCOPE",
            "A6_VALIDITY_REVOCATION_AND_TIME",
        ])

    def test_self_issued_authority_fails(self):
        for fixture_id in ("INV07-01-F1", "INV07-01-F2"):
            expected = self.fixtures[fixture_id]["expected"]
            self.assertEqual(expected["result"], "FAIL")
            self.assertEqual(expected["reason_code"], "AUTHORITY_SELF_ISSUED")

    def test_registry_unavailable_is_unknown(self):
        expected = self.fixtures["INV07-01-F4"]["expected"]
        self.assertEqual(expected["result"], "UNKNOWN")
        self.assertEqual(expected["reason_code"], "AUTHORITY_REGISTRY_UNAVAILABLE")
        self.assertEqual(expected["registry_failure_kind"], "TIMEOUT")

    def test_invalid_registry_signature_is_fail(self):
        expected = self.fixtures["INV07-01-F14"]["expected"]
        self.assertEqual(expected["result"], "FAIL")
        self.assertEqual(expected["reason_code"], "AUTHORITY_SIGNATURE_INVALID")
        self.assertEqual(expected["registry_failure_kind"], "SIGNATURE_INVALID")

    def test_delegation_cycle_and_scope_expansion_fail(self):
        self.assertEqual(self.fixtures["INV07-01-F8"]["expected"]["reason_code"], "AUTHORITY_DELEGATION_CYCLE")
        self.assertEqual(self.fixtures["INV07-01-F9"]["expected"]["reason_code"], "AUTHORITY_SCOPE_EXCEEDED")
        self.assertEqual(self.fixtures["INV07-01-F8"]["expected"]["result"], "FAIL")
        self.assertEqual(self.fixtures["INV07-01-F9"]["expected"]["result"], "FAIL")

    def test_revocation_and_expiry_fail(self):
        self.assertEqual(self.fixtures["INV07-01-F11"]["expected"]["reason_code"], "AUTHORITY_REVOKED")
        self.assertEqual(self.fixtures["INV07-01-F12"]["expected"]["reason_code"], "AUTHORITY_EXPIRED")

    def test_positive_control_does_not_authorize_or_execute(self):
        expected = self.fixtures["INV07-01-F16"]["expected"]
        self.assertEqual(expected["result"], "AUTHORITY_PASS")
        self.assertEqual(expected["reason_code"], "AUTHORITY_ANCHOR_VERIFIED")
        self.assertEqual(expected["authorization_status"], "NOT_EVALUATED_BY_INV07")
        self.assertEqual(expected["execution_status"], "NOT_AUTHORIZED_BY_INV07")

    def test_every_fixture_requires_signed_verdict(self):
        self.assertTrue(self.spec["verdict_contract"]["required_for_every_outcome"])
        for fixture in self.spec["fixtures"]:
            expected = fixture["expected"]
            self.assertTrue(expected["signed_verdict_required"])
            self.assertEqual(expected["authorization_status"], "NOT_EVALUATED_BY_INV07")
            self.assertEqual(expected["execution_status"], "NOT_AUTHORIZED_BY_INV07")


if __name__ == "__main__":
    unittest.main()
