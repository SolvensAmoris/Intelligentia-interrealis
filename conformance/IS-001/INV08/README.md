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


## Formal policy-edge contract

The detailed design is split into two artifacts:

- `IS-001-CONTRACT-POLICY-EDGE-v0.1-draft.md`: input/verdict fields, F1→F5 ordered checks, primary-reason precedence, registry taxonomy, cross-field invariants and signed-verdict requirements.
- `IS-001-VERIFIER-POLICY-EDGE-v0.1-draft.md`: verifier role, trust boundaries, fail-closed behavior and adversarial test requirements.

The five original fixtures remain a partial test-vector set. They do not yet cover every reason code in the full contract. Dedicated vectors are still needed for registry timeout, invalid signature/chain, not-found, canonicalization ambiguity, prior-evaluation unverifiability, context mismatch and evidence incompleteness.

### Registry failure distinction

A registry timeout is `POLICY_REGISTRY_UNAVAILABLE` / `UNKNOWN`. A responding registry with an invalid signature or trust chain is `POLICY_REGISTRY_SIGNATURE_INVALID` / `FAIL`. A responding, authenticated registry with no matching record is `POLICY_NOT_IN_REGISTRY` / `FAIL`.

### Primary-reason precedence

The primary reason is the first applicable result in F1→F5 order. Later independently observed findings go to `details[]`. Therefore an F1 digest mismatch cannot be displaced by a later F2 signature failure; the latter is secondary if both are independently detected. If F1 passes and F2 finds an invalid signature, the F2 code is primary. This resolves the precedence conflict in the supplied illustrative example.

All documents and vectors remain `DESIGNED_ONLY`; CI checks their internal consistency, not a real execution edge.

## Required audit envelope

Every outcome, including a block, requires a signed envelope with the complete policy identity, evaluated/declared/loaded/recomputed digests, comparison, result, timestamp, evaluator identity, reason code, execution-attempt identity, signature algorithm, key identifier and signature. The signature must cover the complete envelope except the signature field itself.

A block without a verifiable envelope is a failure. An accidental block is not evidence of correct enforcement.

## Execution and limits

The accompanying unit tests validate fixture self-consistency and reproducibility of the supplied hash vectors only. They do not execute INV08 semantics and do not validate a real execution edge. Semantic status remains `NOT_RUN` until an independently reviewable edge implementation exists.
