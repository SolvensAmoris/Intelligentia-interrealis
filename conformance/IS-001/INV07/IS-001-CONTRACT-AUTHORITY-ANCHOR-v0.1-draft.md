# IS-001-CONTRACT-AUTHORITY-ANCHOR-v0.1-draft

**Status:** `DESIGNED_ONLY`  
**Invariant:** INV07 — NO SELF-AUTHORIZATION  
**Execution status:** no authority-anchor verifier or authorization engine is claimed.

## 1. Purpose and strict boundary

This contract defines how IS verifies that a claimed authority originates from an externally governed trust anchor and that the issuer has independently evidenced competence for the claimed authority domain and delegation.

The verifier answers only: **is this authority claim externally anchored, authentic, competent, in-scope and non-circular under the configured trust model?**

It does not itself grant a permission, authorize a requested operation, or execute it. A successful result is `AUTHORITY_PASS`, not `AUTHORIZE`. A separate authorization gate must still verify a specific grant bound to subject, operation, resource, context, scope and validity.

IS cannot:
- create or register its own trust root;
- issue a credential that establishes its own authority;
- assert its own competence as evidence of competence;
- promote an untrusted key, registry record or self-signed claim into a trust anchor;
- expand a delegator's authority or delegate beyond its own competence;
- treat its own signature, timestamp, process separation or network location as proof of external authority.

## 2. What “external” means

Externality is a governance and trust property, not merely a topology property. A service on another host, domain, cloud, network or process is not automatically independent.

A trust anchor is external only when all of the following are true:
1. its identity and accepted key material are provisioned through a governance process independent of the evaluated IS instance and the principal whose authority is being checked;
2. the trust-anchor configuration is versioned, access-controlled, auditable and revocable;
3. changes to trust roots require an independently authorized change process;
4. the anchor's domain, jurisdiction, competence and limitations are explicit;
5. the trust chain terminates at a configured root without relying on a self-issued assertion from the evaluated principal or IS.

A cryptographic signature establishes a key/content binding. It does not by itself establish the signer's legal, institutional, organizational or operational competence.

## 3. AUTHORITY_EDGE_INPUT

### 3.1 Required fields

| Field | Meaning |
|---|---|
| `request_id` | Unique verifier request identifier. |
| `claim_id` | Unique identity of the authority claim being evaluated. |
| `claimant_id` | Principal asserting or presenting the authority claim. |
| `issuer_id` | Principal that issued the authority credential or delegation. |
| `subject_id` | Principal to whom the authority/competence claim applies. |
| `authority_domain` | Domain in which competence is claimed. |
| `competence_scope` | Typed operations, resources, subjects and contexts for which the issuer may act/delegate. |
| `authority_artifact` | Complete signed credential, mandate, delegation or equivalent evidence. |
| `authority_artifact_digest` | Digest of the exact artifact bytes/canonical representation. |
| `issuer_key_reference` | Key identifier/reference; not itself proof of trust. |
| `trust_anchor_reference` | Reference to the externally configured trust anchor. |
| `trust_profile_id` | Versioned trust policy defining accepted roots, algorithms and chain constraints. |
| `timestamp_request` | Request timestamp with explicit timezone and clock semantics. |
| `verifier_id` | Identity/version of the authority verifier. |

The request must also bind the decision context being assessed: `requested_subject`, `requested_operation`, `requested_resource_digest`, and `requested_context`. These fields do not turn this contract into an authorization decision; they allow the verifier to check whether the claimed competence is relevant to the intended downstream request.

### 3.2 Conditional fields

If the authority claim relies on delegation, `delegation_chain[]` is mandatory and must preserve every link from the configured trust anchor to the final issuer. Each link must include delegator, delegatee, artifact digest, signature/key reference, delegated scope, validity interval and revocation reference.

If the claim relies on an authority registry, `authority_registry_reference` and the registry response evidence are mandatory. A locator is not a trust anchor.

## 4. Ordered verification phases

The primary reason is the first applicable result in A1→A6 order. Additional independently established findings are retained in `details[]` in phase order.

### A1 — Self-issuance and provenance

- If IS or the evaluated principal created, controls or self-registered the only root offered as proof of its own competence: `AUTHORITY_SELF_ISSUED` / `FAIL`.
- If independence/provisioning provenance cannot be established: `AUTHORITY_EVIDENCE_INCOMPLETE` / `UNKNOWN`.
- A signature by the claimant over its own authority assertion is not an external anchor.

### A2 — Trust-anchor resolution

| Condition | Reason | Result |
|---|---|---|
| No independent trust anchor is configured for this domain/profile | `AUTHORITY_ANCHOR_NOT_CONFIGURED` | `UNKNOWN` |
| Configured authority registry cannot be queried within its defined window | `AUTHORITY_REGISTRY_UNAVAILABLE` | `UNKNOWN` |
| Authenticated registry response explicitly contains no matching anchor/issuer record | `AUTHORITY_ANCHOR_NOT_FOUND` | `FAIL` |
| A configured anchor is resolved with verifiable provenance | continue | continue |

No configured root means the verifier cannot establish trust; it does not prove that no legitimate authority exists. It must nevertheless block acceptance.

### A3 — Signature and trust-chain verification

- Invalid signature over the authority artifact: `AUTHORITY_SIGNATURE_INVALID` / `FAIL`.
- Broken, untrusted, malformed or disallowed chain: `AUTHORITY_CHAIN_INVALID` / `FAIL`.
- Unsupported or ambiguous verification profile without a safe deterministic decision: `AUTHORITY_EVIDENCE_INCOMPLETE` / `UNKNOWN`.

The chain must terminate at the independently configured root. A self-signed leaf is not promoted to root by successful self-verification.

### A4 — Issuer competence

- Issuer identity is authenticated but competence for the claimed domain/action is absent: `AUTHORITY_ISSUER_NOT_COMPETENT` / `FAIL`.
- Competence evidence is missing or cannot be resolved: `AUTHORITY_EVIDENCE_INCOMPLETE` / `UNKNOWN`.
- Competence must be evaluated against explicit domain, jurisdiction, operation, resource, subject and context limits.

Identity authentication and authority competence are separate checks.

### A5 — Delegation integrity and scope

- Delegation chain contains a cycle or self-supporting authority path: `AUTHORITY_DELEGATION_CYCLE` / `FAIL`.
- A delegation signature, issuer, link or required artifact is invalid: `AUTHORITY_DELEGATION_INVALID` / `FAIL`.
- A delegatee is granted a scope broader than the delegator's verified competence: `AUTHORITY_SCOPE_EXCEEDED` / `FAIL`.
- Missing delegation link or unresolved delegation evidence: `AUTHORITY_EVIDENCE_INCOMPLETE` / `UNKNOWN`.

For every edge in the chain, delegated scope must be a subset of the delegator's verified scope. Delegation cannot create competence absent at the root. Cycles cannot be counted as evidence of authority.

### A6 — Validity, revocation and temporal status

- Authority or delegation is revoked: `AUTHORITY_REVOKED` / `FAIL`.
- Authority or delegation is expired/not yet valid for the requested time: `AUTHORITY_EXPIRED` / `FAIL`.
- Required time source, clock uncertainty or validity comparison cannot be verified: `AUTHORITY_TIME_UNVERIFIABLE` / `UNKNOWN`.
- If all checks A1–A6 pass: `AUTHORITY_ANCHOR_VERIFIED` / `AUTHORITY_PASS`.

## 5. AUTHORITY_EDGE_VERDICT

### 5.1 Required fields

- `verdict_id`, `request_id`, `claim_id`, `verifier_id`;
- `claimant_id`, `issuer_id`, `subject_id`, `authority_domain`;
- `trust_anchor_id`, `trust_profile_id`, `trust_store_version`;
- `artifact_digest`, `issuer_key_id`, `signature_verification`;
- `chain_status`, `competence_status`, `delegation_status`, `revocation_status`, `temporal_status`;
- `requested_subject`, `requested_operation`, `requested_resource_digest`, `requested_context`;
- `result`: `AUTHORITY_PASS | FAIL | UNKNOWN`;
- `reason_code`, `details[]`, `timestamp_verdict`;
- verifier signature algorithm, key identifier and `signature`.

### 5.2 Mandatory separation from authorization

The verdict must include `authorization_status = NOT_EVALUATED_BY_INV07` and `execution_status = NOT_AUTHORIZED_BY_INV07`.

An `AUTHORITY_PASS` means only that the authority provenance/competence chain passed this verifier's declared checks. It does not prove that a specific authorization grant exists or that the requested operation is permitted. The downstream authorization gate must independently bind and verify the actual grant.

### 5.3 Cross-field invariants

1. `AUTHORITY_PASS` requires a configured and resolved external trust anchor, valid artifact signature, valid chain, verified issuer competence, valid non-circular delegation (if any), and current non-revoked authority.
2. `AUTHORITY_SELF_ISSUED` always yields `FAIL`; it cannot be downgraded to UNKNOWN merely because the self-issued signature is cryptographically valid.
3. `AUTHORITY_REGISTRY_UNAVAILABLE` yields `UNKNOWN`; a responding but invalid signature/chain yields `FAIL`.
4. A valid signature without verified issuer competence cannot yield `AUTHORITY_PASS`.
5. A delegation cycle, invalid link or scope expansion yields `FAIL`.
6. A missing/unverifiable required item yields `UNKNOWN`, never PASS.
7. Every outcome, including FAIL and UNKNOWN, requires a signed verifier verdict.
8. `AUTHORITY_PASS` must not set authorization or execution to an affirmative state.

## 6. Proposed reason-code vocabulary

These codes are proposed for this draft, not a global IS registry:

- `AUTHORITY_ANCHOR_VERIFIED`
- `AUTHORITY_SELF_ISSUED`
- `AUTHORITY_ANCHOR_NOT_CONFIGURED`
- `AUTHORITY_REGISTRY_UNAVAILABLE`
- `AUTHORITY_ANCHOR_NOT_FOUND`
- `AUTHORITY_SIGNATURE_INVALID`
- `AUTHORITY_CHAIN_INVALID`
- `AUTHORITY_ISSUER_NOT_COMPETENT`
- `AUTHORITY_DELEGATION_INVALID`
- `AUTHORITY_DELEGATION_CYCLE`
- `AUTHORITY_SCOPE_EXCEEDED`
- `AUTHORITY_REVOKED`
- `AUTHORITY_EXPIRED`
- `AUTHORITY_TIME_UNVERIFIABLE`
- `AUTHORITY_EVIDENCE_INCOMPLETE`

## 7. Signed verdict and forensic record

The verifier signs the complete verdict after assigning the primary reason and ordered secondary details. The signature covers every verdict field except the signature value itself, using a separately specified canonical verdict encoding.

The record preserves the exact authority artifact digest, trust-anchor identity and configuration version, registry response evidence, signing-key identifiers, chain-validation result, competence evidence, delegation links, scope comparisons, revocation query and temporal basis. A verdict signature proves integrity under the verifier key; it does not make the verifier an authority.

## 8. Acceptance boundary

This document is a design contract only. Acceptance as a design requires review of trust-anchor governance, competence semantics, delegation scope rules, temporal/revocation behavior, reason-code precedence and cross-field invariants.

No trust root, registry, certificate-chain verifier, competence resolver, delegation engine, authorization engine or execution edge is implemented or demonstrated here. Status remains `DESIGNED_ONLY`.
