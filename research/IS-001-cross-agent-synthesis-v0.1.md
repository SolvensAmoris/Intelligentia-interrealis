# IS-001 — Cross-Agent Synthesis & Architecture Alchemy

**Version:** 0.1-draft  
**Inputs:** Investigador Forense (H-01–H-09, two pieces), Claude (H-01–H-21), Gemini (H-01–H-07).  
**Ruling criterion:** NO EVIDENCE → NO ACCEPTANCE.  
**Status:** analytical synthesis; not an implementation, specification freeze, or authorization to merge source projects into IS.

## 0. Purpose and method

This document compares three independently preserved recovery reports. It extracts convergences, preserves disagreements, separates candidate design principles from historical claims, and proposes a first architecture for IS to test.

A repeated term is not proof of a shared implementation. Similar labels may refer to different mechanisms. Agent classifications remain agent-attributed. No claim is upgraded merely because multiple reports repeat it.

Evidence tiers used here:

- **T1 — Direct artifact inspection recorded:** source files, tests, model, manifest, or code were inspected in the separate technical review IS-001-core-pieces-review-v0.1.md. Tests were not rerun in that review.
- **T2 — Agent-reported artifact:** an agent reports code, tests, repositories, commits, or execution, but the underlying primary artifact was not independently inspected in that report.
- **T3 — Design or conversational proposal:** definitions, architecture, equations, or test plans reported without verified implementation.
- **T4 — Explicit gap / not found:** the report found no supporting mechanism or artifact within its stated search scope.

These tiers describe the quality of the material available to this synthesis, not the truth of the underlying proposition.

## 1. Three-source convergence map

| Candidate concern | Investigador Forense | Claude | Gemini | Synthesis status |
|---|---|---|---|---|
| Evidence must precede acceptance/execution | ATANOR evidence gate; StarkCore layers; H-08 execution sequence | Evidence Ledger “no evidence = BLOCK”; typed TransitionProof verdicts | NO EVIDENCE → NO ACCEPTANCE; fail-closed gate | Strong conceptual convergence; operational contract still to define |
| Detection, verification, authorization, execution are distinct | H-02 Representation/Evidence/Authorization/Execution | Xₜ, Eₜ, Aₜ transition; capability authority | DETECT != VERIFY != AUTHORIZE != EXECUTE | Candidate invariant; formalize as separate typed transitions |
| Evidence is not truth or authorization | OBSERVED ≠ RECONSTRUCTED ≠ INFERRED; proof ≠ decision | operational vs nominal identity; claim/evidence ledger | evidence-gating and structural identity | Strong convergence; preserve provenance and epistemic status |
| Typed relations and DAGs | Evidence Graph relation_type + no-inheritance; Cosmos DAG | Cosmos dependency DAG and structural-hash lessons | causal DAG as geometry of responsibility; Cosmos | Partial convergence only: causal graph ≠ dependency DAG ≠ execution DAG |
| Identity beyond mutable labels | Sₜ / I_A; SHA256 snippet; SYNC_PROTOCOL expected vs real | content-addressed vs mutable-reference; SΩ I₁–I₄ | S(d)=Hash(Canonical(d)); CSO | Convergent design concern; canonicalization and collision rules unresolved |
| Execution-edge verification | GatedCosmosExecutor described, not independently verified in that report | Mirror Gate and TransitionProof are undefined / unverified | CA-002 Mirror Gate, fail-closed runtime | Strong target, weak historical evidence; independently inspected StarkCore v2 offers partial security prototype |
| Independent observer / witness | ATANOR blind protocol; MIOD H003 | witness independence / Mirror Gate named, undefined | explicit KNOWN_GAP | Major unresolved IS-specific problem |
| Authority, delegation, revocation | conceptual authorization and override; H-09 gap | transition authority and monotonic capabilities; source details unverified | separation of stages; no formal authority model | Critical gap; no agent report demonstrates complete external authority lifecycle |
| Uncertainty / unresolved state | R/U/D; PARTIAL/HYPOTHESIS/PENDING/IRRECOVERABLE | ACCEPT/REJECT/ESCALATE; six rejection reasons | UNKNOWN observer gap; NOT_FOUND for IS | Status vocabularies conflict; normalize without erasing source terms |
| Rule mutation and governance | raised as open question | monotonic capabilities; frozen spec defects; Cosmos self-audit warnings | CSO canonicalization, no rule governance evidence | Critical gap; version, approval, revocation and rollback must be explicit |

## 2. The useful chemistry: candidate principles

### P-01 — Typed epistemic pipeline

Keep distinct records for:
1. **Observation:** what a source or instrument actually returned.
2. **Inscription:** the durable trace created or retained by an interaction.
3. **Evidence:** an observation plus provenance, method, time, integrity and scope.
4. **Inference:** a claim derived from evidence, with assumptions and alternatives.
5. **Evaluation:** a bounded assessment against a versioned purpose and rule set.
6. **Authorization:** a decision made by an identifiable authority with scope and expiry.
7. **Execution:** the external effect, bound to the exact authorized decision.

This combines the Forensic ATANOR distinction, MIOD's observer discipline, Claude's evidence ledger / transition framing, and Gemini's phase separation. It does not imply ATANOR's material-reconstruction problem is the same as IS.

### P-02 — No inheritance across semantic types

A verified temporal relation does not verify a causal relation. A valid signature does not verify the signed claim. A hash match does not establish truth, authorization, or semantic identity. A valid proof does not authorize deployment.

Every claim must be evaluated under its own type, source, scope and rule. This is the Evidence Graph no-inheritance rule, strengthened by the StarkCore/Claude distinction between representation, evidence and authority.

### P-03 — UNKNOWN is a first-class result

Missing, malformed, conflicting, stale or unresolvable evidence must not silently become PASS. UNKNOWN is not necessarily proof of falsity, but it cannot authorize execution.

Separate:
- **Evidence intake:** may preserve incomplete material for later analysis.
- **Acceptance / authorization:** fail-closed when required evidence is absent or unresolved.
- **Reevaluation:** may occur with new evidence, a new rule version and a new decision record; it must not rewrite the old result.

This resolves the apparent tension between “FAIL-OPEN over evidence” and “FAIL-CLOSED over conclusion”: intake can remain open; acceptance and execution cannot.

### P-04 — Typed graph, not one universal DAG

IS may need several related graph views, each with its own edge semantics:
- provenance graph: where a record came from;
- epistemic graph: which evidence supports or contradicts a claim;
- temporal graph: before/after/concurrent/unknown;
- causal graph: causal claims with independent support;
- dependency graph: prerequisites for evaluation;
- authorization graph: issuer, delegation, scope and revocation;
- execution graph: decision-to-effect trace.

No edge type inherits validity from another. Cycles must be represented and classified, not silently flattened or discarded. Missing node references are errors/UNKNOWN, not omitted dependencies.

DAX v4.6 provides inspected temporal/cycle semantics as a reference (T1), but its documented defects must not be inherited: dangling dependencies ignored by Kahn traversal, duplicate IDs overwritten, heuristic cycle classification and topology loss during linearization.

### P-05 — Identity is layered

Do not collapse these concepts:
- mutable human-readable label;
- canonical representation;
- content digest;
- signed attestation by a key holder;
- operational identity at a particular time;
- semantic identity across transformations;
- authority to act.

A digest can detect a change relative to a canonicalization procedure. It cannot establish who produced the content, whether the content is true, or whether the action is authorized. Canonicalization must specify schema, ordering, normalization, omitted fields, versioning and collision handling.

### P-06 — Evaluation does not confer authority

IS may evaluate whether stated conditions are met. It must not create the permission it evaluates. An external authority must issue the authorization, with principal, action, resource, scope, policy version, expiry, delegation chain and revocation state.

The evaluator's PASS means only “the declared predicates passed under this evaluation context.” It is not a permission token unless an external authority explicitly binds it to one.

### P-07 — Revalidate at the effect boundary

The execution edge must atomically re-check:
- exact artifact / state digest;
- current policy and rule version;
- current principal and authority;
- scope, expiry and revocation;
- evidence envelope and evaluator result;
- one-time nonce / replay state;
- binding between authorization and intended effect.

A check performed earlier is not sufficient if state can change before execution. Failure or race yields BLOCK/UNKNOWN, with an immutable record.

## 3. Contradictions and tensions that must remain visible

1. **Fail-open vs fail-closed.** Forensic H-02 uses both phrases. Interpret provisionally as open evidence intake but closed acceptance/execution. The source wording must remain preserved until confirmed.
2. **DAG terminology.** Gemini's “causal DAG”, Forensic Evidence Graph and Claude's Cosmos dependency DAG are not interchangeable. A causal graph carries causal semantics; a dependency DAG orders computation; neither is automatically an authorization graph.
3. **Signature vs hash vs fingerprint.** HMAC, SHA-256, content addressing, I_A and epistemic invariants solve different problems. No single “signature” should be used as a synonym for all.
4. **Observer independence vs authority independence.** A blind or independent witness can reduce measurement/evaluation bias; it does not become an external authorizer. Conversely, an external authority may still rely on biased evidence.
5. **Verdict vocabularies.** ATANOR uses VERIFIED/PARTIAL/HYPOTHESIS/PENDING/IRRECOVERABLE; Claude reports ACCEPT, multiple REJECT reasons and ESCALATE; other material uses PASS/FAIL/UNKNOWN. These must not be merged into one enum without mapping semantics.
6. **Implementation status.** Agent reports label some items IMPLEMENTED_UNVERIFIED. The separate technical review directly inspected a StarkCore v2 prototype, DAX code/tests and TICKO model artifacts (T1), but did not rerun tests. This does not verify every Gemini/Claude/Forensic claim or establish production readiness.
7. **IS absence.** All three agents report no prior IS implementation in their search scope. This is a consistent negative finding, not proof that every possible storage location was exhaustively searched. The project remains a new design.

## 4. What the primary technical review changes

The separate technical review inspected:
- **DAX v4.6:** OBS/INF/PRED separation, vector-clock ordering including CONCURRENT/UNKNOWN, candidate relations and cycle handling. It also found concrete defects and limits. T1.
- **StarkCore Security v2:** HMAC-SHA256 token prototype, key states, ACL/deny precedence, replay cache, audit interface and execution gate, with tests and CI workflow present. Tests were not rerun. The gate trusts caller-supplied QC/commit booleans; evidence evaluation classifies booleans rather than verifying evidence; replay/audit/principal state is local/in-memory. T1.
- **TICKO-SC-001:** TLA+ finite-state model and TLC log/manifest (10,964 generated, 593 distinct, depth 6, zero reported errors). Model scope is local and bounded; it does not prove distributed atomicity or real authorization infrastructure. T1.
- **MIOD-001 / H003:** observer and measurement dependence, uncertainty and provenance protocol proposals; no confirmatory physical data in the inspected documents. T1 for document existence/content, not for the underlying hypothesis.

Therefore IS should not rebuild a generic token/ACL engine from scratch. It should define the ontological and epistemic evaluation layer, authority boundary, and atomic integration contract, then reuse/adapt security components only after targeted verification.

## 5. Proposed IS-001 architecture boundary

This is a candidate decomposition for review, not a frozen specification.

~~~text
External Sources / Instruments
          |
          v
[1] Intake & Provenance
          |
          v
[2] Typed Object / State / Event Graph
          |
          v
[3] Evidence & Epistemic Evaluator
          |
          v
[4] Bounded IS Evaluation
          |
          +----> UNKNOWN / REJECT / ESCALATE
          |
          v
[5] External Authority Service
          |
          v
[6] Execution-Edge Gate
          |
          v
[7] Effect / Executor
          |
          v
[8] Append-only Evidence & Decision Ledger
~~~

**Boundary rule:** IS occupies layer 4. It may read typed objects, evidence and policies; produce a versioned evaluation envelope; and explain why a predicate passed, failed or remained unknown. It does not issue identity, permissions, authority, or execute effects. Layers 5 and 7 remain externally governed. Layer 6 verifies the binding atomically immediately before the effect.

### Candidate evaluation envelope

Minimum fields to formalize:
- evaluation_id, subject_ref, object_ref, requested_action, resource_ref;
- purpose_id and purpose_version;
- rule_set_id, rule_set_version and rule_set_digest;
- evidence_refs with source, method, timestamp, integrity, relation type and epistemic status;
- assumptions, conflicts, uncertainty and unresolved dependencies;
- verdict plus typed reasons;
- evaluator identity/version and evaluation timestamp;
- expiry / freshness requirements;
- external authorization reference (nullable; never self-issued);
- execution binding / nonce (created or bound by the external gate, not by evaluation alone).

A PASS without an external authorization reference remains an evaluation result, not permission to execute.

## 6. Canonical status model: proposal for discussion

Do not force evidence status and decision status into one field.

**Evidence status:** OBSERVED, CORROBORATED, CONFLICTED, INCOMPLETE, STALE, UNVERIFIED, INVALID.

**Inference status:** SUPPORTED, REFUTED, HYPOTHESIS, UNRESOLVED, OUT_OF_SCOPE.

**Evaluation verdict:** PASS, FAIL, UNKNOWN, ESCALATE.

**Authorization status:** NOT_REQUESTED, GRANTED, DENIED, EXPIRED, REVOKED, INDETERMINATE.

**Execution status:** NOT_ATTEMPTED, COMMITTED, BLOCKED, FAILED, UNKNOWN_EFFECT.

These are candidate vocabularies. Their transition rules, precedence and allowed combinations require formalization. In particular, UNKNOWN_EFFECT is distinct from BLOCKED: an executor may have an uncertain external outcome after a timeout.

## 7. Priority gaps

| Priority | Gap | Why it blocks IS | Required artifact |
|---|---|---|---|
| P0 | Minimal ontology and typed edge semantics | Cannot determine what is being evaluated | Object/State/Event/Claim/Evidence/Relation schema |
| P0 | Purpose and non-self-amending rule governance | Evaluator could silently expand its own mandate | Purpose contract, versioning, approval, revocation and rollback model |
| P0 | External authority/delegation/revocation | PASS could be mistaken for permission | Authority protocol and trust boundary |
| P0 | Atomic execution binding | TOCTOU can invalidate a prior check | Execution-edge contract and adversarial tests |
| P1 | Observer/witness independence | Evaluator may certify its own inputs | Independence threat model and witness protocol |
| P1 | Evidence provenance and dependency | Correlated evidence may masquerade as corroboration | Provenance/dependency graph and no-inheritance rules |
| P1 | Temporal/concurrent/cycle semantics | Ordering and causal claims can be confused | Typed graph semantics and model checking |
| P1 | Canonicalization and signed envelope | Identity and integrity claims remain ambiguous | Canonical schema, signature profile and test vectors |
| P2 | Durable append-only ledger and external anchoring | Local records can be lost or rewritten | Ledger contract, anchoring and recovery tests |
| P2 | Cross-agent deterministic fixtures | No common acceptance benchmark | Golden fixtures for PASS/FAIL/UNKNOWN and adversarial cases |

## 8. First falsifiable test program

Before implementing the full system, define a small reference model and fixtures that must hold:

1. Temporal VERIFIED must not imply causal VERIFIED.
2. A valid digest/signature must not imply claim truth or execution permission.
3. Missing, stale, malformed or conflicting required evidence must yield UNKNOWN/BLOCK, never PASS.
4. A rule-set change between evaluation and execution must invalidate the old authorization binding.
5. Revoked/expired authority must block even if an earlier evaluation was PASS.
6. A duplicate identifier or dangling graph reference must be rejected or UNKNOWN, never silently overwritten/ignored.
7. A caller-supplied boolean qc_passed=true must not substitute for verifiable QC evidence.
8. A timeout after effect submission must not be mislabeled BLOCKED if the effect may have occurred; record UNKNOWN_EFFECT and reconcile.
9. An evaluator cannot alter its purpose/rules or mint an authority token.
10. Correlated evidence must not be counted as independent corroboration without a dependency model.

Each fixture must define input, expected status, forbidden status, provenance, rule version and reproducible test. Model checking should cover state transitions; property-based/adversarial tests should cover implementation boundaries.

## 9. Decision ledger: reuse, adapt, reject

| Source component | Decision | Reason |
|---|---|---|
| ATANOR I/E/Hₜ/R/U/D and blind protocol | ADAPT | Useful epistemic distinctions; domain is not IS ontology |
| DAX OBS/INF/PRED, vector clocks, UNKNOWN | REUSE AS REFERENCE | Directly inspected; preserve limits and defects |
| Evidence Graph no-inheritance | ADAPT | Strong typed-edge rule; code/tests not independently verified |
| StarkCore v2 token/ACL/replay/gate | REUSE SELECTIVELY | Real prototype inspected; known local-state and caller-trust weaknesses |
| TICKO-SC-001 | REUSE AS MODEL PATTERN | Bounded formal model, not production authorization |
| MIOD observer-dependence protocol | ADAPT | Useful threat model for measurement and evidence; hypotheses remain unconfirmed |
| Mirror Gate / Witness Independence | DESIGN FROM FIRST PRINCIPLES | Names and partial descriptions exist; formal mechanism remains undefined |
| STARDARK / CSO / I_A | KEEP AS CANDIDATE | Canonicalization and fingerprint ideas require exact schema and collision analysis |
| CausalForge / ATANOR / Criptocromo / Chip-4-Elementos | KEEP DOMAIN-LOCAL | Do not import as IS components without a specific, verified interface |
| IS prior implementation | NOT FOUND | IS is a new project; no retrospective attribution |

## 10. Decisions still required

1. Does IS evaluate only admissibility of claims/evidence, or also admissibility of proposed actions? Keep those as separate evaluation profiles if both.
2. What is the exact seed purpose, and who can approve, version, revoke or roll it back?
3. What counts as an independent witness when source, evaluator, infrastructure or operator may share a failure domain?
4. Which external authority model is assumed: single issuer, delegated hierarchy, quorum, or policy service?
5. What effects are in scope for the first prototype, and what executor can provide atomic commit/reconciliation?
6. Which graph relations are mandatory in v0.1, and which remain explicitly unsupported?

## 11. Final ruling

The three recovery reports converge on a need for evidence-bounded evaluation, separation of epistemic validity from authority, typed provenance, and a fail-closed execution boundary. They do not establish one shared historical implementation, nor do they eliminate the major gaps.

The best first version of IS is therefore **not another general-purpose security engine**. It is a bounded evaluator with an explicit ontology, an auditable evidence model, a non-self-amending purpose, typed UNKNOWN states, and a strict external authorization/execution boundary.

**No implementation claim is made. No source project is rebranded as IS. No test result is inferred from a report.**
