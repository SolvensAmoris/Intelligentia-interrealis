# IS-001 Fixture Structure Validator v0.1

**Status:** experimental utility. It validates the fixture package's structure only.

## Run

From the repository root:

```sh
python3 tools/validate_fixtures.py
python3 -m unittest discover -s tests -v
python3 tools/validate_fixtures.py --output validation-report.json
```

The validator uses only the Python standard library. Its default input is
`conformance/IS-001/v0.1/fixtures.json`.

## What it checks

- Exact manifest and fixture key sets.
- Required manifest identity, DESIGN_ONLY status and result vocabulary.
- Fixture count, ID format, uniqueness, order and manifest correspondence.
- Required non-empty text fields, object-valued input/expected fields and
  non-empty forbidden-inference lists.
- Deterministic SHA-256 digests for the package and each fixture when the
  package is structurally valid.

The digest uses this utility's local JSON serialization: UTF-8, sorted keys,
compact separators, non-ASCII characters preserved, and non-finite numbers
rejected. This is **not** declared as IS canonicalization.

## Status semantics

- `validation_status=VALID`: the package passed these structural checks.
- `validation_status=INVALID`: one or more structural checks failed.
- `semantic_evaluation=NOT_RUN`: always. The tool does not execute fixtures.

Per-fixture `structural_status` reports package structural validity; it is not
a fixture outcome. Per-fixture `evaluation_status` remains `NOT_RUN`.

## Explicit non-goals

This tool is not a JSON Schema 2020-12 validator. It does not interpret
`expected`, execute `must_not`, assess evidence, establish authority, decide
truth, validate ontology relations, or prove IS conformance. In particular,
a successful report is not a PASS for any of the fifteen adversarial cases.

A semantic reference oracle must be designed separately, with independently
reviewable rules and evidence. Do not silently grow this structural validator
into that oracle.
