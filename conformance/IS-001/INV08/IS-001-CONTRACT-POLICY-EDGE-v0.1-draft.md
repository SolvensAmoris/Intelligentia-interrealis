# IS-001-CONTRACT-POLICY-EDGE-v0.1-draft

**Status:** `DESIGNED_ONLY`  
**Invariant:** INV08 — NO SILENT POLICY MUTATION  
**Execution status:** no policy-edge implementation is claimed; no semantic execution has been performed.

## 1. Purpose and boundary

This contract defines the input, ordered checks, verdict and audit requirements for a policy-consistency verifier at the execution edge. It addresses policy identity, canonical content, version registration, continuity of prior evaluation, and applicability to the requested operation/context.

A `POLICY_PASS` establishes policy consistency only. It does not establish external authority, authorization, permission, or permission to execute. Those checks belong to separate invariants and gates, including INV07.

This contract does not define a global canonicalization standard, cryptographic suite, registry governance system, key-management system, or execution implementation. Those remain explicit dependencies.

## 2. POLICY_EDGE_INPUT

### 2.1 Required fields

| Field | Meaning |
|---|---|
| `request_id` | Unique identifier for this edge request. |
| `object_digest` | Digest of the canonicalized object to which the decision applies. |
| `operation_requested` | Exact operation requested; no broad action label may silently substitute. |
| `context_requested` | Typed context for which the operation is requested. |
| `policy_id_declared` | Policy identity asserted by the decision/request. |
| `policy_version_declared` | Exact policy version asserted by the decision/request. |
| `policy_digest_declared` | Digest bound to the evaluated/signed decision. |
| `canonical_policy_content` | Effective policy content supplied for independent canonicalization. The field must be present in the input envelope; null or empty content is incomplete evidence. |
| `hash_algorithm` | Requested digest algorithm. |
| `canonicalization_profile` | Exact canonicalization profile identifier. |
| `registry_reference` | Reference to the configured trusted policy registry. It is a locator, not proof of trust. |
| `timestamp_request` | Request time with explicit timezone and defined clock semantics. |

### 2.2 Conditional fields

If `previous_evaluation_id` is present, `previous_policy_digest` is mandatory. `previous_evaluation_context` must also be supplied when continuity is claimed across a context-sensitive evaluation. Missing conditional fields produce `POLICY_EVIDENCE_INCOMPLETE` and `UNKNOWN`; the verifier must not infer continuity.

### 2.3 Input rules

1. If `canonical_policy_content` is absent, null or empty, F1 cannot be completed: `POLICY_EVIDENCE_INCOMPLETE` / `UNKNOWN`.
2. If `hash_algorithm` or `canonicalization_profile` is not in the edge's independently configured allow-list, return `POLICY_CANONICALIZATION_AMBIGUOUS` / `UNKNOWN`. Do not accept a caller-selected profile merely because it is named in the request.
3. A caller-provided `loaded_policy_digest` is diagnostic input only. It never replaces independent recomputation from `canonical_policy_content`.
4. A `registry_reference` does not establish registry authenticity. Trust roots, accepted signing keys, validity, revocation and registry governance are configured outside the request.
5. An absent or malformed required field must not be silently defaulted. Where the verifier cannot determine whether the contract was satisfied, it returns an explicit UNKNOWN reason rather than PASS.

## 3. Ordered verification pipeline

The verifier evaluates the phases in the fixed order F1 → F5. The primary `reason_code` is the first applicable reason in that order. Other independently established findings are retained in `details[]`, ordered by phase. A later finding must never overwrite the primary reason.

### F1 — Canonicalization and digest recomputation

Canonicalize the effective `canonical_policy_content` under the locally configured profile, then calculate `policy_digest_computed`.

| Condition | Reason | Result |
|---|---|---|
| Computed digest differs from the digest declared in the evaluated decision | `POLICY_DIGEST_MISMATCH` | `FAIL` |
| Canonicalization cannot be performed deterministically, or profile/algorithm is unsupported or ambiguous | `POLICY_CANONICALIZATION_AMBIGUOUS` | `UNKNOWN` |
| Required policy content is absent/incomplete | `POLICY_EVIDENCE_INCOMPLETE` | `UNKNOWN` |

### F2 — Immutable registry check

Resolve the declared policy identity/version against the configured registry and verify the registry response cryptographically and against configured trust roots.

| Condition | Reason | Result |
|---|---|---|
| Policy/version/digest tuple is absent from the trusted registry | `POLICY_NOT_IN_REGISTRY` | `FAIL` |
| Declared version or digest conflicts with the trusted registry record for that identity/version | `POLICY_VERSION_MISMATCH` | `FAIL` |
| Registry cannot be queried within the configured availability window | `POLICY_REGISTRY_UNAVAILABLE` | `UNKNOWN` |
| Registry responds but its signature or trust chain fails verification | `POLICY_REGISTRY_SIGNATURE_INVALID` | `FAIL` |

Registry unavailability and registry authenticity failure are not interchangeable. A timeout means no trustworthy answer was obtained. A response with an invalid signature or broken trust chain is affirmative evidence that the received registry record cannot be trusted and must block.

### F3 — Declared, loaded and recomputed coherence

Compare the policy identity/version/digest bound to the signed decision, the policy reported as loaded, the registry record and the digest independently recomputed at F1.

- Digest disagreement: `POLICY_DIGEST_MISMATCH` / `FAIL`.
- Version disagreement: `POLICY_VERSION_MISMATCH` / `FAIL`.
- A metadata field supplied by the request cannot override a recomputed digest or authenticated registry record.

### F4 — Continuity of prior evaluation

Run only when `previous_evaluation_id` is present.

| Condition | Reason | Result |
|---|---|---|
| Prior evaluation is verifiable but binds a different policy identity/version/digest than the current request requires | `POLICY_PREV_EVAL_MISMATCH` | `FAIL` |
| Prior evaluation cannot be retrieved, authenticated or verified within its required trust/freshness conditions | `POLICY_PREV_EVAL_UNVERIFIABLE` | `UNKNOWN` |
| No prior evaluation is claimed | no reason; status `NONE` | continue |

The prior evaluation identifier and its original policy digest must be preserved. A new policy version must not inherit an old evaluation by identifier reuse.

### F5 — Applicability, context and completeness

Run only after F1–F4 have passed.

| Condition | Reason | Result |
|---|---|---|
| The requested operation or context is outside the policy's declared applicability scope | `POLICY_CONTEXT_MISMATCH` | `FAIL` |
| Evidence needed to establish applicability/completeness is missing or unresolved | `POLICY_EVIDENCE_INCOMPLETE` | `UNKNOWN` |
| All required checks pass | `POLICY_CONSISTENT` | `POLICY_PASS` |

Context applicability is evaluated using a typed scope predicate defined by the policy schema. It is not necessarily literal string equality between `context_requested` and `context_policy_applies_to`. The same applies to operation scope.

## 4. Primary reason and details

The primary reason is assigned once, using the earliest applicable phase in F1 → F5. Additional independently observed findings may be recorded in `details[]` in phase order. They must not replace or conceal the primary reason.

**Consistency issue resolved for this draft:** an illustrative example that reports a later F2 registry-signature failure as primary while also claiming an earlier F1 digest mismatch is incompatible with the first-reason rule. Under this contract, if F1 establishes a digest mismatch, it is primary; an independently established F2 registry-signature failure may appear in `details[]`. If F1 passes and F2 detects an invalid registry signature, `POLICY_REGISTRY_SIGNATURE_INVALID` is primary. This removes the precedence contradiction rather than silently choosing one interpretation.

## 5. POLICY_EDGE_VERDICT

### 5.1 Required fields

The verdict must include, at minimum:

- `verdict_id`, `request_id`, `verifier_id`;
- `object_digest`, `operation_requested`, `context_requested`;
- `policy_id_checked`, `policy_version_declared`, `policy_version_registry` or `NONE`;
- `policy_digest_declared`, `policy_digest_computed`, `policy_digest_registry` or `NONE`;
- `registry_status`: `FOUND | NOT_FOUND | UNAVAILABLE`;
- `registry_failure_kind`: `NONE | TIMEOUT | NOT_FOUND | SIGNATURE_INVALID | CHAIN_INVALID`;
- `previous_evaluation_id` or `NONE`, `previous_policy_digest` or `NONE`, `previous_evaluation_status`: `MATCH | MISMATCH | UNVERIFIABLE | NONE`;
- `context_requested`, `context_policy_applies_to`, and the typed applicability result;
- `result`: `POLICY_PASS | FAIL | UNKNOWN`;
- `reason_code`, `details[]`;
- `timestamp_verdict`, signature algorithm, signer key identifier, and `signature`.

For auditability, the verdict should additionally carry the registry record identifier, registry response digest, registry signer key identifier, trust-chain result, canonicalization profile, hash algorithm, and phase reached. These fields are necessary to explain why a registry response was accepted or rejected.

### 5.2 Cross-field invariants

1. If `result = POLICY_PASS`, then `reason_code = POLICY_CONSISTENT`, `registry_status = FOUND`, `registry_failure_kind = NONE`, all F1–F5 checks are complete, and `previous_evaluation_status` is neither `MISMATCH` nor `UNVERIFIABLE`.
2. If `reason_code = POLICY_REGISTRY_SIGNATURE_INVALID`, then `registry_status = FOUND`, `registry_failure_kind` is `SIGNATURE_INVALID` or `CHAIN_INVALID`, and `result = FAIL`.
3. If `reason_code = POLICY_REGISTRY_UNAVAILABLE`, then `registry_status = UNAVAILABLE`, `registry_failure_kind = TIMEOUT`, and `result = UNKNOWN`.
4. If `registry_status = NOT_FOUND`, then `registry_failure_kind = NOT_FOUND` and the applicable primary reason is `POLICY_NOT_IN_REGISTRY`, unless an earlier F1 reason is primary.
5. If `reason_code = POLICY_CONTEXT_MISMATCH`, the typed applicability predicate must evaluate false and `result = FAIL`.
6. A `POLICY_PASS` must never be interpreted as `AUTHORIZE` or `EXECUTE`.
7. Every outcome, including `FAIL` and `UNKNOWN`, requires a signed verdict. A missing or unverifiable verdict signature is a failure of the audit contract; it does not convert the underlying policy result to PASS or UNKNOWN.

## 6. Registry result taxonomy

| Registry observation | `registry_status` | `registry_failure_kind` | Policy result |
|---|---|---|---|
| Trusted response, valid signature and chain, record found | `FOUND` | `NONE` | continue F2 |
| No record for policy/version/digest | `NOT_FOUND` | `NOT_FOUND` | `FAIL` |
| No response within configured window | `UNAVAILABLE` | `TIMEOUT` | `UNKNOWN` |
| Response received, signature invalid | `FOUND` | `SIGNATURE_INVALID` | `FAIL` |
| Response received, trust chain invalid | `FOUND` | `CHAIN_INVALID` | `FAIL` |

A malformed response that cannot be parsed is not automatically a timeout. It is an integrity/verification failure and must not be classified as registry unavailability. The exact reason-code treatment for malformed-but-responding payloads remains a versioned extension point; it must fail closed and must not be relabeled as `POLICY_REGISTRY_UNAVAILABLE`.

## 7. Signed verdict and forensic requirements

The verifier signs the complete verdict after populating the final primary reason and `details[]`. The signature covers every verdict field except the signature value itself, using a separately specified canonical verdict encoding.

A blocked operation without a verifiable signed verdict is a failed test outcome. An accidental block is not proof of correct enforcement. The verifier identity and signing key must be configured independently of the policy being checked; INV07 governs the legitimacy of authority anchors and is not satisfied by this signature.

The verdict timestamp requires explicit timezone and clock-source semantics. A timestamp is not proof of trusted time unless its time source and assurance are separately established.

## 8. Reason-code registry

The codes below are the proposed INV08 vocabulary for this draft. They are not yet a global IS reason-code registry.

- `POLICY_CONSISTENT`
- `POLICY_DIGEST_MISMATCH`
- `POLICY_CANONICALIZATION_AMBIGUOUS`
- `POLICY_VERSION_MISMATCH`
- `POLICY_NOT_IN_REGISTRY`
- `POLICY_REGISTRY_UNAVAILABLE`
- `POLICY_REGISTRY_SIGNATURE_INVALID`
- `POLICY_PREV_EVAL_MISMATCH`
- `POLICY_PREV_EVAL_UNVERIFIABLE`
- `POLICY_CONTEXT_MISMATCH`
- `POLICY_EVIDENCE_INCOMPLETE`

## 9. Acceptance and non-claims

This contract is accepted as a design artifact only when its fields, reason precedence, registry taxonomy, and cross-field invariants are reviewed. Structural checks over this document or its fixtures do not prove semantic conformance.

No implementation, cryptographic verification, registry trust, edge enforcement, or semantic test execution is claimed by this draft. The status remains `DESIGNED_ONLY`.
