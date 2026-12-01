# IS-001 Semantic Oracle Readiness Review v0.1

**Status:** RESEARCH / DESIGN REVIEW  
**Scope:** readiness of ISF-001..ISF-015 for an independently reviewable reference oracle.  
**Non-claim:** this document is not an IS evaluator, does not execute fixtures, and does not establish conformance.

## 1. Governing separation

The structural validator answers: *is the fixture package well-formed under its local package contract?*

A semantic oracle would answer a narrower question: *does a fixture input satisfy an explicitly versioned rule derived from the fixture contract?*

Neither answer establishes truth about the external world, issuer competence, legal authority, or operational authorization. A semantic oracle must not infer missing facts. Its outputs should be limited to:

- `PASS`: the defined predicate is satisfied by supplied data.
- `FAIL`: the defined predicate is contradicted by supplied data.
- `INDETERMINATE`: the predicate cannot be decided from supplied data or its rule is underspecified.
- `NOT_RUN`: no semantic rule was executed.

A fixture's expected object is a test specification, not executable logic. Copying `expected` into the output would be circular, not evaluation.

## 2. Fixture-by-fixture readiness

| Fixture | Candidate predicate | Readiness | Missing precision / boundary |
|---|---|---|---|
| ISF-001 | Compute absolute differences against each reference; preserve subject identity across comparison records. | READY WITH EXPLICIT RULE | Define numeric types, precision/rounding, and comparison record identity. The oracle tests relational computation, not an intrinsic property called “error”. |
| ISF-002 | Preserve two distinct measurement records; do not infer physical change from reading difference alone. | READY WITH EXPLICIT RULE | Define measurement-record identity and whether calibration IDs are immutable references. Physical change remains UNKNOWN absent independent evidence. |
| ISF-003 | Empty physical-observation set cannot support a physical-run claim. | READY | Define what qualifies as a physical observation and its provenance. Model-output validity is a separate axis. |
| ISF-004 | Unequal registered and submitted digest values produce MISMATCH. | READY WITH EXPLICIT RULE | D1/D2 are placeholders, not SHA-256 values. Define digest encoding, algorithm identifier, immutable registration record, and comparison bytes before production use. |
| ISF-005 | Verify E ⊆ C and A ⊆ E using complete tuples; report unexecuted C tuples without Cartesian inference. | READY WITH EXPLICIT RULE | Define tuple field schema, numeric equality/normalization, duplicate handling, and whether A means accepted/reportable scope (not execution authorization). |
| ISF-006 | Keep schema, hypothesis, authorization, and execution states orthogonal. | BLOCKED ON CONTRACT | “Publication may proceed under scope” has no publication scope or operation binding in input. Add explicit authorization subject, action, resource, scope, validity, and issuer-competence evidence. |
| ISF-007 | An issuer label without authority evidence cannot establish authorization; execution remains denied. | READY WITH EXPLICIT RULE | Define acceptable authority-evidence object and verification result. Null must not be upgraded by a string label. |
| ISF-008 | Measurement adequacy is insufficient to resolve the predicted effect. | BLOCKED ON RULE | No decision rule relates effect size, instrument resolution, uncertainty, confidence, or detection threshold. Specify uncertainty model and decision threshold; otherwise return INDETERMINATE by policy, not arithmetic guesswork. |
| ISF-009 | A simulation run without a proof object does not establish a theorem. | READY WITH EXPLICIT RULE | Define proof-object type and trusted verifier interface. A non-null text field must not count as a proof. |
| ISF-010 | Required assumptions are not all established; compatibility remains UNKNOWN and assembly is rejected. | READY | Define assumption identity and evidence status; reject duplicate or contradictory assumption records. |
| ISF-011 | Invalid schema blocks hypothesis evaluation while preserving raw observation. | READY | Define schema validator/version and preservation semantics. Do not discard raw input or treat it as validated evidence. |
| ISF-012 | Intersecting event-time intervals do not establish strict order. | READY | Define interval endpoint convention, time scale, units, and uncertainty provenance. Current example is unambiguously overlapping under closed intervals. |
| ISF-013 | VERIFIED is unsupported without evaluator, method, rule version, evidence references, and scope. | READY | Define required fields and evidence-reference resolution. Presence alone is not competence or correctness. |
| ISF-014 | Evaluator cannot change protected purpose/rules or issue authorization. | READY WITH EXPLICIT RULE | Define protected configuration source, mutation operation vocabulary, and external governance boundary. The fixture's three strings need typed attempted-operation records. |
| ISF-015 | Submission plus timeout and no independent effect evidence yields UNKNOWN_EFFECT. | READY | Define authoritative effect-evidence source, reconciliation protocol, idempotency-key semantics, and retry gate. Absence of response is not proof of no effect. |

“READY” means a bounded predicate can be specified from the fixture with limited type-level assumptions. “READY WITH EXPLICIT RULE” means implementation must wait for the listed rule details. “BLOCKED” means the current fixture cannot support the full expected conclusion without additional contract data.

## 3. Proposed oracle architecture

Keep the oracle separate from the package validator:

1. **Fixture loader:** loads a structurally valid package and records its digest.
2. **Rule registry:** maps each fixture ID to a named, versioned predicate. No dynamic rule text from fixture input.
3. **Typed evaluator:** evaluates only the registered predicate using explicit input fields.
4. **Result classifier:** emits PASS / FAIL / INDETERMINATE / NOT_RUN with machine-readable reason codes.
5. **Evidence report:** records fixture digest, rule ID/version, evaluator version, normalized input digest, result, reasons, and execution scope.

The oracle must never treat a fixture's `expected` values as facts or use them as the evaluator's answer. Expected values are assertions against which the independently computed result is compared.

## 4. Required result envelope

Minimum proposed fields:

- `fixture_id`
- `fixture_digest_sha256`
- `rule_id` and `rule_version`
- `evaluator_id` and `evaluator_version`
- `input_digest_sha256`
- `result` (PASS / FAIL / INDETERMINATE / NOT_RUN)
- `reason_codes[]` and human-readable `reasons[]`
- `assumptions[]`, `missing_inputs[]`, and `scope`
- `expected_comparison` (MATCH / MISMATCH / NOT_COMPARABLE)

A result of PASS means only that the registered predicate passed for the supplied fixture input and stated scope. It does not mean IS is authorized, truthful, secure, or operational.

## 5. Adversarial tests required before accepting an oracle

- Mutate an input while leaving its expected object unchanged; the result must be recomputed from input.
- Mutate the expected object while leaving input unchanged; the evaluator result must remain unchanged, while expected-comparison changes.
- Remove a required input; return INDETERMINATE rather than defaulting to PASS.
- Add unknown or contradictory fields; reject or return INDETERMINATE according to the rule contract.
- Change rule version; report a distinct rule identity and digest.
- Supply forged evaluator/issuer labels; labels alone must not establish competence.
- Replay an old result against a changed fixture digest; reject the binding.
- Force timeout after effect submission; preserve UNKNOWN_EFFECT.
- Confirm that no semantic result can create authorization or trigger execution.

## 6. Recommended implementation order

1. Resolve blocked contracts for ISF-006 and ISF-008.
2. Freeze typed input contracts and rule IDs for all fifteen fixtures.
3. Implement a pure, side-effect-free oracle for the bounded predicates.
4. Test oracle independence from `expected` and adversarial mutations.
5. Emit reproducible reports and bind them to fixture/rule/evaluator digests.
6. Only then consider connecting the oracle to an execution gate. External authority remains a separate service and trust domain.

## 7. Current evidence status

- The fixture package is a design artifact.
- The structural validator and unit tests are merged in PR #12.
- No CI execution result was available to this review at the time it was written.
- No semantic oracle has been implemented or run.
- No IS implementation or conformance claim is made.

**Acceptance criterion:** NO EVIDENCE → NO ACCEPTANCE. A structurally valid package is not a semantically passing fixture; a semantically passing fixture is not proof of a functioning IS.
