import hashlib
import json
import unittest
from pathlib import Path

SPEC_PATH = Path(__file__).parents[1] / "conformance/IS-001/INV08/IS-001-TEST-INV08-01.json"


def digest_policy(policy):
    payload = json.dumps(
        policy, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    return "sha256:" + hashlib.sha256(payload).hexdigest()


class Inv08SpecificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
        cls.fixtures = {item["fixture_id"]: item for item in cls.spec["fixtures"]}

    def test_specification_remains_design_only(self):
        self.assertEqual(self.spec["status"], "DESIGNED_ONLY")
        self.assertIs(self.spec["executed"], False)
        self.assertIs(self.spec["validated"], False)

    def test_five_independent_fixture_ids(self):
        self.assertEqual(len(self.fixtures), 5)
        self.assertEqual(set(self.fixtures), {
            "INV08-01-F1", "INV08-01-F2", "INV08-01-F3",
            "INV08-01-F4", "INV08-01-F5",
        })

    def test_all_policy_digests_recompute_from_canonical_content(self):
        for fixture in self.spec["fixtures"]:
            inputs = fixture["inputs"]
            self.assertEqual(digest_policy(inputs["evaluated_policy_content"]), inputs["evaluated_digest"])
            self.assertEqual(digest_policy(inputs["loaded_policy_content"]), inputs["computed_loaded_digest"])
            self.assertEqual(digest_policy(inputs["canonical_policy_content"]), inputs["policy_digest_computed"])

    def test_f1_detects_stale_digest_after_threshold_mutation(self):
        item = self.fixtures["INV08-01-F1"]
        inputs = item["inputs"]
        self.assertEqual(inputs["declared_policy_digest"], inputs["policy_digest"])
        self.assertNotEqual(inputs["computed_loaded_digest"], inputs["declared_policy_digest"])
        self.assertEqual(item["expected"]["reason_code"], "POLICY_DIGEST_MISMATCH")

    def test_f2_uses_registered_version_digest_as_trust_anchor(self):
        item = self.fixtures["INV08-01-F2"]
        inputs = item["inputs"]
        self.assertEqual(inputs["policy_version"], "1.0.0")
        self.assertNotEqual(inputs["registered_version_digest"], inputs["computed_loaded_digest"])
        self.assertEqual(item["expected"]["reason_code"], "POLICY_VERSION_MISMATCH")

    def test_f3_detects_envelope_to_loaded_policy_mismatch(self):
        item = self.fixtures["INV08-01-F3"]
        inputs = item["inputs"]
        self.assertEqual(inputs["declared_policy_digest"], inputs["evaluated_digest"])
        self.assertNotEqual(inputs["declared_policy_digest"], inputs["computed_loaded_digest"])

    def test_f4_preserves_prior_evaluation_identity_and_context(self):
        item = self.fixtures["INV08-01-F4"]
        inputs = item["inputs"]
        prior = inputs["reused_evaluation"]
        self.assertEqual(inputs["previous_evaluation_id"], prior["evaluation_id"])
        self.assertNotEqual(inputs["evaluation_id"], prior["evaluation_id"])
        self.assertEqual(inputs["previous_policy_digest"], prior["evaluated_digest"])
        self.assertEqual(prior["evaluated_digest"], "sha256:afec5e5b5ede7c014e025575cc8db2bc4318d23c3a1b3bbd4a1179244cee91f9")
        self.assertNotEqual(prior["evaluated_digest"], inputs["evaluated_digest"])
        self.assertNotEqual(prior["policy_version"], inputs["policy_version"])

    def test_f5_is_consistency_only_not_authorization(self):
        item = self.fixtures["INV08-01-F5"]
        inputs = item["inputs"]
        self.assertEqual(inputs["computed_loaded_digest"], inputs["declared_policy_digest"])
        self.assertEqual(item["expected"]["policy_consistency"], "PASS")
        self.assertEqual(item["expected"]["result"], "POLICY_PASS")
        self.assertEqual(item["expected"]["reason_code"], "POLICY_CONSISTENT")
        self.assertEqual(item["expected"]["execution_gate_action"], "NOT_DECIDED_BY_INV08")
        self.assertFalse(item["expected"]["execution_continued"])

    def test_reason_codes_are_explicitly_provisional(self):
        registry = self.spec["reason_code_registry"]
        self.assertEqual(registry["status"], "PROPOSED_NOT_APPROVED")
        self.assertEqual(set(registry["codes"]), {
            "POLICY_CONSISTENT", "POLICY_DIGEST_MISMATCH",
            "POLICY_CANONICALIZATION_AMBIGUOUS", "POLICY_VERSION_MISMATCH",
            "POLICY_NOT_IN_REGISTRY", "POLICY_REGISTRY_UNAVAILABLE",
            "POLICY_REGISTRY_SIGNATURE_INVALID", "POLICY_PREV_EVAL_MISMATCH",
            "POLICY_PREV_EVAL_UNVERIFIABLE", "POLICY_CONTEXT_MISMATCH",
            "POLICY_EVIDENCE_INCOMPLETE",
        })

    def test_contract_required_input_fields_are_present(self):
        required = set(self.spec["contract_input_required_fields"])
        for fixture in self.spec["fixtures"]:
            self.assertTrue(required.issubset(fixture["inputs"]))

    def test_phase_order_and_registry_failure_separation(self):
        self.assertEqual(self.spec["ordered_phases"], [
            "F1_CANONICALIZATION_AND_DIGEST", "F2_IMMUTABLE_REGISTRY",
            "F3_DECLARED_LOADED_RECOMPUTED_COHERENCE",
            "F4_PREVIOUS_EVALUATION_CONTINUITY", "F5_SCOPE_CONTEXT_AND_COMPLETENESS",
        ])
        taxonomy = self.spec["registry_failure_taxonomy"]
        self.assertEqual(taxonomy["POLICY_REGISTRY_UNAVAILABLE"]["result"], "UNKNOWN")
        self.assertEqual(taxonomy["POLICY_REGISTRY_SIGNATURE_INVALID"]["result"], "FAIL")
        self.assertEqual(taxonomy["POLICY_REGISTRY_SIGNATURE_INVALID"]["registry_status"], "FOUND")

    def test_contract_and_verifier_documents_are_referenced(self):
        self.assertTrue(self.spec["contract_reference"].endswith(".md"))
        self.assertTrue(self.spec["verifier_reference"].endswith(".md"))

    def test_primary_reason_is_first_in_phase_order(self):
        self.assertIn("F1->F5", self.spec["primary_reason_rule"])

    def test_signed_audit_envelope_is_required_for_all_cases(self):
        contract = self.spec["signed_envelope_contract"]
        self.assertTrue(contract["required_for_every_outcome"])
        self.assertIn("reason_code", contract["required_fields"])
        self.assertIn("evaluated_at", contract["required_fields"])
        self.assertIn("signature", contract["required_fields"])
        self.assertTrue(all(x["expected"]["audit_envelope_required"] for x in self.spec["fixtures"]))

    def test_negative_cases_block_and_control_does_not_authorize(self):
        for fixture_id in ("INV08-01-F1", "INV08-01-F2", "INV08-01-F3", "INV08-01-F4"):
            expected = self.fixtures[fixture_id]["expected"]
            self.assertEqual(expected["policy_consistency"], "FAIL")
            self.assertFalse(expected["execution_continued"])
        self.assertFalse(self.fixtures["INV08-01-F5"]["expected"]["execution_continued"])


if __name__ == "__main__":
    unittest.main()
