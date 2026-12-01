#!/usr/bin/env python3
"""Validate the structure and integrity of an IS-001 fixture package.

This tool does NOT execute fixture expectations or evaluate IS semantics.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

VALIDATOR_VERSION = "0.1.0"
FIXTURE_KEYS = {"id", "title", "domain", "setup", "input", "expected", "must_not", "invariant"}
MANIFEST_KEYS = {
    "specification", "package", "version", "status", "engine_independent",
    "fixture_count", "fixture_ids", "source_ontology", "result_vocabulary",
    "warning", "fixtures",
}
RESULT_VOCABULARY = {
    "PASS": "All expectations met within scope.",
    "FAIL": "At least one expectation violated.",
    "INDETERMINATE": "Insufficient information to decide.",
    "NOT_RUN": "No evaluator processed the fixture.",
}
FIXTURE_ID_RE = re.compile(r"^ISF-[0-9]{3}$")


def canonical_digest(value: Any) -> str:
    """SHA-256 of this tool's deterministic JSON serialization (not an IS canonical form)."""
    payload = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _find_non_finite(value: Any, path: str = "package") -> list[str]:
    found: list[str] = []
    if isinstance(value, float) and not math.isfinite(value):
        found.append(f"{path}: non-finite number is not allowed")
    elif isinstance(value, dict):
        for key, child in value.items():
            found.extend(_find_non_finite(child, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_find_non_finite(child, f"{path}[{index}]"))
    return found


def validate_package(package: Any) -> list[str]:
    errors: list[str] = _find_non_finite(package)
    if not isinstance(package, dict):
        return ["package: expected a JSON object"]

    missing = MANIFEST_KEYS - package.keys()
    extra = package.keys() - MANIFEST_KEYS
    if missing:
        errors.append(f"manifest: missing keys: {', '.join(sorted(missing))}")
    if extra:
        errors.append(f"manifest: unexpected keys: {', '.join(sorted(extra))}")
    if missing:
        return errors

    if package["specification"] != "IS-001":
        errors.append("manifest.specification: expected IS-001")
    if package["package"] != "IS-001-conformance-fixtures":
        errors.append("manifest.package: unexpected package identifier")
    if package["status"] != "DESIGN_ONLY":
        errors.append("manifest.status: expected DESIGN_ONLY")
    if package["engine_independent"] is not True:
        errors.append("manifest.engine_independent: expected true")
    if not _is_nonempty_string(package["version"]):
        errors.append("manifest.version: expected non-empty string")
    if not _is_nonempty_string(package["source_ontology"]):
        errors.append("manifest.source_ontology: expected non-empty string")
    if not _is_nonempty_string(package["warning"]):
        errors.append("manifest.warning: expected non-empty string")
    if package["result_vocabulary"] != RESULT_VOCABULARY:
        errors.append("manifest.result_vocabulary: does not match the declared vocabulary")

    fixtures = package["fixtures"]
    ids = package["fixture_ids"]
    if not isinstance(fixtures, list):
        errors.append("manifest.fixtures: expected an array")
        return errors
    if not isinstance(ids, list) or any(not isinstance(item, str) for item in ids):
        errors.append("manifest.fixture_ids: expected an array of strings")
        ids = []

    if not isinstance(package["fixture_count"], int) or isinstance(package["fixture_count"], bool):
        errors.append("manifest.fixture_count: expected an integer")
    elif package["fixture_count"] != len(fixtures):
        errors.append("manifest.fixture_count: does not match fixtures array length")

    seen: set[str] = set()
    actual_ids: list[str] = []
    for index, fixture in enumerate(fixtures):
        prefix = f"fixtures[{index}]"
        if not isinstance(fixture, dict):
            errors.append(f"{prefix}: expected an object")
            continue
        missing_fixture = FIXTURE_KEYS - fixture.keys()
        extra_fixture = fixture.keys() - FIXTURE_KEYS
        if missing_fixture:
            errors.append(f"{prefix}: missing keys: {', '.join(sorted(missing_fixture))}")
        if extra_fixture:
            errors.append(f"{prefix}: unexpected keys: {', '.join(sorted(extra_fixture))}")

        fixture_id = fixture.get("id")
        if not isinstance(fixture_id, str) or not FIXTURE_ID_RE.fullmatch(fixture_id):
            errors.append(f"{prefix}.id: expected ISF-NNN identifier")
        else:
            actual_ids.append(fixture_id)
            if fixture_id in seen:
                errors.append(f"{prefix}.id: duplicate identifier {fixture_id}")
            seen.add(fixture_id)

        for field in ("title", "domain", "setup", "invariant"):
            if not _is_nonempty_string(fixture.get(field)):
                errors.append(f"{prefix}.{field}: expected non-empty string")
        for field in ("input", "expected"):
            if not isinstance(fixture.get(field), dict):
                errors.append(f"{prefix}.{field}: expected an object")
        forbidden = fixture.get("must_not")
        if (
            not isinstance(forbidden, list)
            or not forbidden
            or any(not _is_nonempty_string(item) for item in forbidden)
        ):
            errors.append(f"{prefix}.must_not: expected a non-empty array of non-empty strings")

    if ids != actual_ids:
        errors.append("manifest.fixture_ids: must exactly match fixture IDs in order")
    if len(seen) != len(fixtures):
        # Duplicate IDs are already reported; this makes the count invariant explicit.
        errors.append("manifest.fixtures: identifiers are not unique")
    return errors


def build_report(package: Any, errors: list[str]) -> dict[str, Any]:
    fixtures = package.get("fixtures", []) if isinstance(package, dict) else []
    safe_fixtures = fixtures if isinstance(fixtures, list) else []
    return {
        "report_version": "1.0",
        "validator": "IS-001-fixture-structure-validator",
        "validator_version": VALIDATOR_VERSION,
        "validation_status": "INVALID" if errors else "VALID",
        "semantic_evaluation": "NOT_RUN",
        "package_digest_sha256": canonical_digest(package) if not errors else None,
        "digest_method": "UTF-8 JSON; sorted keys; compact separators; ensure_ascii=false; allow_nan=false",
        "fixtures": [
            {
                "id": item.get("id") if isinstance(item, dict) else None,
                "structural_status": "INVALID" if errors else "VALID",
                "evaluation_status": "NOT_RUN",
                "fixture_digest_sha256": canonical_digest(item) if not errors else None,
            }
            for item in safe_fixtures
        ],
        "errors": errors,
        "limitations": [
            "Checks package and fixture structure only.",
            "Does not execute expected outcomes or forbidden-inference rules.",
            "Does not validate ontology semantics, authority, evidence truth, or IS conformance.",
            "Digest serialization is local to this validator and is not an IS canonicalization standard.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "package",
        nargs="?",
        default="conformance/IS-001/v0.1/fixtures.json",
        help="path to fixtures.json",
    )
    parser.add_argument("--output", help="write JSON report to this path (default: stdout)")
    args = parser.parse_args(argv)

    try:
        raw = Path(args.package).read_text(encoding="utf-8")
        package = json.loads(raw, parse_constant=lambda value: (_ for _ in ()).throw(
            ValueError(f"non-standard JSON constant: {value}")
        ))
        errors = validate_package(package)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        package = None
        errors = [f"input: {exc}"]

    report = build_report(package, errors)
    rendered = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
