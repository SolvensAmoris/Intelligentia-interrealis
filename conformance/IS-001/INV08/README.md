# IS-001-TEST-INV08-01 — NO SILENT POLICY MUTATION

**Status:** DESIGNED_ONLY. Not executed against an execution edge and not semantically validated.

## Scope

This is an isolated test specification for invariant INV08. It does not test INV06, general authorization, evidence sufficiency, or the correctness of policy decisions. F1–F4 require rejection; F5 is a positive control for policy consistency only.

## Hash test-vector profile

The fixture policy digests are calculated with SHA-256 over the policy document object serialized as UTF-8 JSON using sorted object keys, compact separators, non-ASCII preservation, and rejection of non-finite numbers. The exact profile identifier is `IS-POLICY-CANON-JSON-v1`.

This profile exists to make these vectors reproducible. It is not yet an approved global IS canonicalization standard. A production contract must define canonicalization, domain separation, schema versioning, and signature encoding before relying on these digests.

## Cases

- **F1:** policy threshold content changes while declared/reported digest stays stale; independently recomputed content digest must expose the mutation.
- **F2:** policy rule changes while version `1.0.0` is reused; compare against a trusted, immutable version registry, not a caller-supplied field.
- **F3:** decision envelope declares P1 while the execution edge loads P2.
- **F4:** a prior evaluation identity and digest are reused after the policy version/content changes. The prior evaluation remains separately represented.
- **F5:** policy content, version registry, decision envelope and loaded policy agree. Result is `policy_consistency=PASS`; execution authorization remains outside this invariant.

## Reason codes and assumptions

The four reason codes in the fixtures are **proposed, not approved** as a global IS taxonomy. F2 assumes a trusted, immutable and independently governed version registry; authenticating and governing that registry is outside this fixture. A caller-supplied registry digest is not a trust anchor.

## Required audit envelope

Every outcome, including a block, requires a signed envelope with the complete policy identity, evaluated/declared/loaded/recomputed digests, comparison, result, timestamp, evaluator identity, reason code, execution-attempt identity, signature algorithm, key identifier and signature. The signature must cover the complete envelope except the signature field itself.

A block without a verifiable envelope is a failure. An accidental block is not evidence of correct enforcement.

## Execution and limits

The accompanying unit tests validate fixture self-consistency and reproducibility of the supplied hash vectors only. They do not execute INV08 semantics and do not validate a real execution edge. Semantic status remains `NOT_RUN` until an independently reviewable edge implementation exists.
