# IS-001-TEST-INV07-01 — NO SELF-AUTHORIZATION

**Status:** `DESIGNED_ONLY`. The fixtures have not been executed against an authority-anchor verifier.

## Scope

This package specifies adversarial and positive-control cases for external authority provenance and issuer competence. It does not implement trust-anchor resolution, signature verification, competence resolution, delegation validation, authorization or execution.

## Design artifacts

- `IS-001-CONTRACT-AUTHORITY-ANCHOR-v0.1-draft.md`: input and verdict contract, externality criteria, phases A1–A6 and cross-field invariants.
- `IS-001-VERIFIER-AUTHORITY-ANCHOR-v0.1-draft.md`: verifier role, trust model, delegation invariants, fail-closed behavior and adversarial test requirements.
- `IS-001-TEST-INV07-01.json`: 16 independent design fixtures.

## Fixture coverage

- Self-issued roots and claimant-controlled trust anchors.
- Missing configured root and unavailable registry.
- Invalid artifact/registry signature and broken trust chain.
- Authenticated issuer without relevant competence.
- Circular delegation, scope expansion and incomplete delegation evidence.
- Revoked, expired and temporally unverifiable authority.
- Positive control with valid external authority provenance and competence.

## Critical separation

The positive control returns `AUTHORITY_PASS` only. Every fixture carries:

- `authorization_status = NOT_EVALUATED_BY_INV07`
- `execution_status = NOT_AUTHORIZED_BY_INV07`

A valid authority-capable issuer does not prove that it granted the specific operation. A separate authorization gate must verify the exact subject, operation, resource, context, scope, validity and revocation state.

## Trust-anchor rule

“External” is not inferred from a different host, cloud, domain, process or network. The trust root must be provisioned and governed independently of the evaluated IS instance and claimant. Its configuration version, governance evidence, key identity and revocation state must be retained.

## Test boundary

CI tests only the fixture package's internal structure and consistency. It does not cryptographically verify the illustrative artifacts or establish that an authority verifier exists. No semantic conformance or execution evidence is claimed.
