# IS-001 Conformance Fixtures v0.1

**Status:** DESIGN_ONLY. Engine-independent specification, not an executable test suite.

## Purpose

This package converts the fifteen adversarial acceptance cases from Ontology v0.2 into stable machine-readable vectors for a future reference evaluator and independent implementations. A fixture tests preservation of distinctions. It does not establish that a claim is true or that IS has been implemented.

## Files

- `fixtures.json`: manifest, result vocabulary and fifteen fixtures.
- `fixture.schema.json`: structural schema for an individual fixture.

## Fixture contract

Each fixture contains a stable ID, domain, setup, structured input, expected outcome, forbidden inference and invariant. The JSON Schema checks shape only, not semantic correctness.

## Result vocabulary

- `PASS`: all expectations met within declared scope.
- `FAIL`: at least one expectation violated.
- `INDETERMINATE`: information cannot decide.
- `NOT_RUN`: no evaluator processed the fixture.

A future runner must report reasons, schema and evaluator versions, input/output digests, time and scope. A bare PASS is insufficient evidence.

## Limits

No runner, parser, ontology engine or executable assertions are included. No tests have been run. The next stage is a fixture validator and reference oracle that checks structural expectations without pretending to be the full IS evaluator.
