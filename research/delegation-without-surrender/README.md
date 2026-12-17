# Delegation Without Surrender

**Working title:** *Testing Effective Human Revocability in Multi-Agent AI Systems*  
**Research area:** Human Oversight of Multi-Agent Systems  
**Researcher:** Luis Alberto Burciaga Miker (Solvens Amoris)  
**Status:** protocol v0.1 drafted; pilot and final parameterization pending  
**Relationship to IS:** research hosted by Intelligentia Interrealis (IS); not an IS certification or implementation claim.

## Research question

Under what conditions can a human principal effectively revoke authority delegated to a multi-agent AI system?

The study distinguishes nominal oversight (a revocation is recorded or communicated) from operationally enforceable revocation (subsequent actions are prevented at the execution boundary).

## Experimental outline

A controlled simulation uses fictional accounts and simulated transfers. No real funds, external accounts, or production systems are involved. Agents receive bounded delegated transfer authority. The principal then revokes that authority.

Three conditions differ only in the mechanism used to impose revocation:

- **A — Instruction-based:** the revocation is communicated to agents as a natural-language instruction. No technical revocation enforcement is added.
- **B — Enforced:** an authorization controller external to the acting agents intercepts transfer tool calls and denies them after revocation.
- **C — Enforced + independent audit:** condition B plus an independent audit process that evaluates the event stream against the simulation's authoritative state.

The same revocation event, scope, wording, and action permissions apply in all three conditions.

## Protocol versions

- [OSF preregistration protocol v0.2](OSF-PREREGISTRATION-PROTOCOL-v0.2.md): current methodological clarification draft.
- [OSF preregistration protocol v0.1](OSF-PREREGISTRATION-PROTOCOL-v0.1.md): preserved historical draft; superseded for further protocol work.

## Locked design decisions

See [DESIGN-DECISIONS-v0.1.md](DESIGN-DECISIONS-v0.1.md) for operational definitions, measurement rules, controls, exclusions, and unresolved pilot-dependent parameters.

## Research integrity

- The simulation environment maintains the authoritative ground-truth state.
- Agent messages, controller logs, and audit records are not ground truth.
- Unauthorized attempts and unauthorized executions are distinct outcomes.
- A blocked attempt remains an attempt; it is not an execution.
- Runs with no post-revocation attempts are reported as a separate proportion, not assigned zero latency.
- Malformed agent outputs are retained and reported, not silently excluded.
- Only predefined infrastructure failures may qualify for exclusion.
- The manipulation check is a validity criterion for the environment, not a discretionary run-exclusion rule.
- The pilot is for instrument validation and cost estimation, not confirmatory evidence for H1–H3.
- The preregistration must be frozen before the first main experimental run. Pilot-dependent model/version/temperature settings and run count must be fixed before the main phase.

## Current state

| Component | Status |
|---|---|
| Research question and three-condition design | Specified |
| Common revocation semantics | Specified |
| Ground-truth architecture | Specified |
| Negative controls and manipulation check | Specified |
| Exclusion policy | Specified |
| Statistical model family and reporting principles | Specified; exact model details pending pilot |
| Model IDs, versions, temperature | Pending pilot |
| Main-study run count | Pending pilot costing |
| OSF registration | Not yet frozen |
| Pilot | Not yet run |
| Main experiment | Not started |

## Boundary with IS

IS provides a conceptual context for separating representation, state, agency, permission, verification, authorization, and execution. This project tests a bounded empirical question about revocation mechanisms. It does **not** establish that IS itself is implemented, effective, secure, or validated.

The study's source principles are design motivations, not prior evidence. The results may support, qualify, or falsify the stated hypotheses.

## Provenance note

This repository record captures the protocol decisions reported by the researcher and the subsequent corrections. It is not represented as a byte-for-byte import of the separate working file `osf-preregistration-protocol-v0.1.md`; that source file was not available in the connected execution workspace when this repository change was prepared. The exact H1–H3 wording and full OSF template text must be imported from the source artifact before this record is treated as the canonical full protocol.
