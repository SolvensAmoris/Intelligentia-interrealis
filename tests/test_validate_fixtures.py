import copy
import json
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))

from validate_fixtures import build_report, validate_package


FIXTURES_PATH = Path(__file__).parents[1] / "conformance/IS-001/v0.1/fixtures.json"


class FixtureValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.valid_package = json.loads(FIXTURES_PATH.read_text(encoding="utf-8"))

    def test_repository_package_is_structurally_valid(self):
        self.assertEqual(validate_package(self.valid_package), [])

    def test_duplicate_fixture_id_is_rejected(self):
        package = copy.deepcopy(self.valid_package)
        package["fixtures"][1]["id"] = package["fixtures"][0]["id"]
        self.assertTrue(any("duplicate identifier" in e for e in validate_package(package)))

    def test_missing_required_fixture_field_is_rejected(self):
        package = copy.deepcopy(self.valid_package)
        del package["fixtures"][0]["expected"]
        self.assertTrue(any("missing keys" in e for e in validate_package(package)))

    def test_unknown_fixture_field_is_rejected(self):
        package = copy.deepcopy(self.valid_package)
        package["fixtures"][0]["surprise"] = True
        self.assertTrue(any("unexpected keys" in e for e in validate_package(package)))

    def test_fixture_id_manifest_order_must_match(self):
        package = copy.deepcopy(self.valid_package)
        package["fixture_ids"].reverse()
        self.assertTrue(any("must exactly match" in e for e in validate_package(package)))

    def test_wrong_input_type_is_rejected(self):
        package = copy.deepcopy(self.valid_package)
        package["fixtures"][0]["input"] = []
        self.assertTrue(any(".input: expected an object" in e for e in validate_package(package)))

    def test_empty_forbidden_inference_list_is_rejected(self):
        package = copy.deepcopy(self.valid_package)
        package["fixtures"][0]["must_not"] = []
        self.assertTrue(any(".must_not:" in e for e in validate_package(package)))

    def test_report_never_claims_semantic_execution(self):
        errors = validate_package(self.valid_package)
        report = build_report(self.valid_package, errors)
        self.assertEqual(report["validation_status"], "VALID")
        self.assertEqual(report["semantic_evaluation"], "NOT_RUN")
        self.assertTrue(all(f["evaluation_status"] == "NOT_RUN" for f in report["fixtures"]))

    def test_non_finite_numeric_values_are_rejected(self):
        package = copy.deepcopy(self.valid_package)
        package["fixtures"][0]["input"]["bad_number"] = float("nan")
        self.assertTrue(any("non-finite number" in e for e in validate_package(package)))

    def test_non_object_package_is_rejected(self):
        self.assertTrue(validate_package([]))


if __name__ == "__main__":
    unittest.main()
