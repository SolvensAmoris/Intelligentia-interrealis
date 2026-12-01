# IS-001-VERIFIER-AUTHORITY-ANCHOR-v0.1-draft

**Status:** `DESIGNED_ONLY`  
**Implementation:** not present or demonstrated by this document.

## 1. Role

The Authority Anchor Verifier checks that an authority claim is rooted in an independently governed trust anchor, that the issuer is competent for the claimed domain and that any delegation chain is valid, bounded, non-circular and current.

It does not issue authority, create trust roots, grant a permission, authorize an operation or execute one.

## 2. Trust model

The trust-anchor set is provisioned outside the evaluated IS instance through an independently authorized governance process. The verifier consumes a versioned trust-store snapshot and records its identity. It cannot add, replace, bootstrap or promote a root during the same evaluation in which that root is used to validate its own authority.

Externality is not inferred from:
- a different server, cloud, domain, process or network;
- a valid cryptographic signature alone;
- a timestamp or append-only log alone;
- absence from a detected graph cycle alone;
- an issuer's own assertion of competence.

The trust model must identify who governs roots, how changes are approved, how keys are revoked, and how the verifier knows which trust-store version was active.

## 3. Evaluation algorithm

1. Parse the request without silently defaulting required fields.
2. Identify whether the presented root or authority claim is self-issued or controlled by IS/the evaluated principal (A1).
3. Resolve the trust anchor from the configured trust-store snapshot (A2).
4. Verify artifact signatures and every link to the configured root (A3).
5. Resolve issuer identity and independently evidenced competence for the claimed domain and scope (A4).
6. Verify each delegation link, cycle freedom and scope monotonicity (A5).
7. Check effective dates, trusted time basis and revocation (A6).
8. Assign the first applicable reason in A1→A6 order; retain additional independently established findings in `details[]`.
9. Sign a complete verdict for every result.
10. Return `AUTHORITY_PASS`, `FAIL` or `UNKNOWN` to the next gate. Do not call the executor or authorize the requested operation.

## 4. Delegation invariants

For every delegation edge (D_i \rightarrow D_{i+1}):
- the delegator must already have verified competence;
- the delegation artifact must be signed by a competent delegator;
- the delegatee identity must match the recipient;
- delegated scope must be a subset of the delegator's verified scope;
- validity must not exceed the delegator's own validity;
- revocation and expiry propagate to dependent delegations;
- the chain must terminate at a configured external trust anchor;
- a strongly connected component or self-loop in the authority/delegation chain cannot establish competence.

A cycle is a failure of the claimed delegation chain, not a reason to reject unrelated evidence or all operational cycles elsewhere in IS.

## 5. Result semantics

| Observation | Result | Reason |
|---|---|---|
| Valid external anchor, chain, competence, delegation and temporal status | `AUTHORITY_PASS` | `AUTHORITY_ANCHOR_VERIFIED` |
| Self-issued/self-anchored authority claim | `FAIL` | `AUTHORITY_SELF_ISSUED` |
| Registry timeout | `UNKNOWN` | `AUTHORITY_REGISTRY_UNAVAILABLE` |
| Responding registry/credential signature invalid | `FAIL` | `AUTHORITY_SIGNATURE_INVALID` |
| Trust chain invalid | `FAIL` | `AUTHORITY_CHAIN_INVALID` |
| Issuer identity valid but competence absent | `FAIL` | `AUTHORITY_ISSUER_NOT_COMPETENT` |
| Delegation cycle or scope expansion | `FAIL` | `AUTHORITY_DELEGATION_CYCLE` / `AUTHORITY_SCOPE_EXCEEDED` |
| Required evidence or temporal basis unavailable | `UNKNOWN` | `AUTHORITY_EVIDENCE_INCOMPLETE` / `AUTHORITY_TIME_UNVERIFIABLE` |

## 6. Separation from authorization

The verifier verdict must set:
- `authorization_status = NOT_EVALUATED_BY_INV07`
- `execution_status = NOT_AUTHORIZED_BY_INV07`

A downstream authorization gate must separately verify an actual grant binding the exact subject, operation, resource, context, scope, validity and revocation state. The existence of an authority-capable issuer does not prove that the issuer granted this particular operation.

## 7. Required adversarial tests before implementation acceptance

- IS attempts to register or sign its own trust root.
- Claimant self-signs a competence assertion and presents it as the only root.
- External registry unavailable versus responding with an invalid signature.
- Valid signature whose chain terminates at an unconfigured root.
- Authenticated issuer lacks competence for the requested domain/operation.
- Delegation cycle A→B→A.
- Delegatee receives broader scope than delegator.
- Delegation validity exceeds delegator validity.
- Authority revoked after issuance.
- Authority expired or not yet valid.
- Time source/uncertainty cannot establish validity.
- Valid authority anchor but no specific authorization grant exists.
- Valid authority anchor for a different subject/resource/context.
- Verifier emits PASS without a signed verdict or without a recorded trust-store version.

These are design requirements, not executed tests. No implementation is claimed.
