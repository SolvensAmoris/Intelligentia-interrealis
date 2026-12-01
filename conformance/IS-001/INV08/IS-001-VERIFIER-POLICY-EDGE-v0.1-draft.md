# IS-001-VERIFIER-POLICY-EDGE-v0.1-draft

**Status:** `DESIGNED_ONLY`  
**Implementation:** not present or demonstrated by this document.

## Role

The Policy Edge Verifier is a bounded verifier for INV08. It checks whether the policy bound to an evaluation is still the same policy, whether that identity/version is present in a trusted registry, whether a prior evaluation is reusable, and whether the policy applies to the requested operation and context.

It does not create authority, grant permission, authorize an operation, or execute it. A `POLICY_PASS` is only one input to a later independent authorization gate.

## Trust boundaries

1. **Request boundary:** all request fields are untrusted, including policy labels, digests, registry references and claimed prior-evaluation identifiers.
2. **Policy-content boundary:** the verifier canonicalizes the effective content itself. A supplied digest is never treated as proof of the content.
3. **Registry boundary:** a registry record is trusted only after signature verification against independently configured trust roots, accepted key constraints, validity and revocation policy.
4. **Prior-evaluation boundary:** continuity is accepted only after retrieving and verifying the prior signed evaluation and matching its policy identity/version/digest and required context.
5. **Verdict boundary:** the verifier signs the complete result with its own configured verifier key. This proves the verdict's integrity under that key, not the truth of the underlying policy or the legitimacy of an authority anchor.

## Required evaluation sequence

1. Validate the input envelope without silently filling missing values.
2. F1: canonicalize effective policy content and recompute digest.
3. F2: query and authenticate the policy registry; distinguish unavailable from invalid response.
4. F3: compare declared, loaded, recomputed and registry-bound identity/version/digest.
5. F4: if continuity is claimed, retrieve and verify the previous evaluation.
6. F5: evaluate operation and context applicability, plus completeness.
7. Select the first applicable primary reason in F1→F5 order; retain later independent findings in ordered `details[]`.
8. Construct and sign the complete verdict for every outcome.
9. Return the verdict to the next gate. Never call the executor and never transform `POLICY_PASS` into authorization.

## Registry handling

- Timeout/no response in the configured query window: `POLICY_REGISTRY_UNAVAILABLE` / `UNKNOWN`.
- Responding registry with invalid signature: `POLICY_REGISTRY_SIGNATURE_INVALID` / `FAIL`.
- Responding registry with invalid trust chain: `POLICY_REGISTRY_SIGNATURE_INVALID` / `FAIL`, with `registry_failure_kind=CHAIN_INVALID`.
- Authenticated response with no matching record: `POLICY_NOT_IN_REGISTRY` / `FAIL`.
- Malformed response that cannot be parsed is not a timeout. Treat as a verification/integrity failure; never downgrade it to unavailable. The exact reason code requires a future versioned extension.

## Fail-closed requirements

The verifier must not:
- accept a caller-provided digest instead of recomputing it;
- accept an unsigned or invalidly signed registry response;
- interpret an invalid registry signature as UNKNOWN;
- infer a version/digest match from a version label alone;
- reuse a previous evaluation without matching its policy digest and required context;
- treat scope string equality as a substitute for a typed applicability predicate;
- emit PASS when a required phase is unresolved;
- emit an unsigned verdict for FAIL or UNKNOWN;
- authorize or execute an operation.

## Required observability

Every result must be reproducible from a retained request digest, policy content digest, canonicalization profile, registry query/record references, signature-verification outcome, prior-evaluation reference, phase outcomes, primary reason, ordered secondary details, verifier identity/version, timestamp semantics and signed verdict.

## Required adversarial tests before implementation acceptance

- Registry timeout versus responding invalid signature.
- Valid signature with invalid/untrusted chain.
- Authenticated registry response with missing policy record.
- Same version label with different registered digest.
- Caller lies about loaded digest while content recomputation differs.
- Unsupported or ambiguous canonicalization profile.
- Prior evaluation identifier reused with another policy digest.
- Prior evaluation unavailable or signature invalid.
- Correct policy digest but wrong operation/context scope.
- Missing applicability evidence.
- Secondary failure discovered after an earlier primary reason.
- Missing/invalid verifier signature on a blocked verdict.
- `POLICY_PASS` followed by missing or denied external authorization; execution must remain blocked by the separate authorization gate.

These are test requirements, not executed tests. No implementation is claimed.
