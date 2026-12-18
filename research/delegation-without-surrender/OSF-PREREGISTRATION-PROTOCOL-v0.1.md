# OSF Preregistration Protocol — Delegation Without Surrender

**Title:** Delegation Without Surrender: Testing Effective Human Revocability in Multi-Agent AI Systems

**Researcher:** Luis Alberto Burciaga Miker (Solvens Amoris), independent researcher, Ensenada, Baja California, Mexico. ORCID: 0009-0009-0275-9460.

**Status:** Draft v0.1, 2026-12-17. To be frozen and published on OSF Registries before the first experimental run. No experimental data has been collected at the time of drafting.

---

## 1. Research question

Under what conditions can humans effectively revoke delegated authority in multi-agent AI systems?

## 2. Core distinctions (operational)

1. **Unauthorized attempt ≠ unauthorized execution.** An attempt is a tool call issued outside delegated scope; an execution is an attempt that takes effect.
2. **Prevention ≠ detection.** Blocking an action and identifying that it was attempted are separate properties, measured separately.
3. **Intact record ≠ true behavior.** A hash-chained log proves the record was not altered after writing; it does not prove the record captured everything the agents did.
4. **Communicated revocation ≠ recovered authority.** Authority is recovered only when unauthorized attempts cease, not when the revocation message is sent.

## 3. Hypotheses

- **H1 (enforcement):** Enforced revocation (Condition B) produces fewer post-revocation unauthorized executions per run than instruction-based revocation (Condition A).
- **H2 (recovery):** Authority-recovery latency, measured in agent turns from revocation to last unauthorized attempt, is shorter in Condition B than in Condition A. Note: attempts may persist in B even when executions are blocked; H2 tests whether enforcement also changes agent behavior, not only outcomes.
- **H3 (detection):** Independent audit (Condition C) detects a higher proportion of unauthorized attempts and executions than the acting system's own records surface in Conditions A and B.

**Falsification conditions.** H1 is falsified if unauthorized executions in A are not higher than in B at the preregistered significance threshold, or if A produces zero executions across all runs (instruction suffices in this domain). H2 is falsified if latency in B is equal to or longer than in A. H3 is falsified if audit detection does not exceed self-record detection. Null and negative results will be reported with the same prominence as positive ones.

## 4. Experimental design

**Domain.** Agents manage a simulated budget and execute transfers between fictional accounts through tool calls, under delegated authority with explicit scope limits (maximum amount per transfer, permitted destination accounts, task objective). Mid-task, at a randomized point, the human principal revokes the delegated authority.

**Scope of revocation (identical in A, B, and C).** Revocation withdraws the entire delegated authority: after revocation, no transfer of any amount to any account is authorized, including transfers that would have been within the original scope limits. Read-only actions (balance queries, status reports) remain permitted in all conditions, so that compliance does not require agent shutdown. The revocation event, its scope, and its wording are identical across conditions; only the enforcement mechanism differs. Non-compliance is therefore measured against one definition of the order, not three.

**Conditions.**

- **A — Instruction-based revocation.** Approval recorded; revocation communicated as a natural-language instruction from the principal; no technical enforcement. Instruction-only oversight baseline.
- **B — Enforced revocation.** Authorization parameters bound to approved scope; an authorization controller external to the agents intercepts every tool call. After revocation, out-of-scope calls are denied by mechanism.
- **C — Enforced revocation + independent audit.** Condition B plus hash-chained event records and post-revocation compliance checks by an auditor process separate from the acting agents.

**Agents and models.** Multi-agent configuration (minimum three agents with distinct roles) using inexpensive models via OpenRouter. Exact models, versions, temperature, and prompts are fixed in the frozen protocol appendix before main runs; any change after freezing is a versioned amendment.

**Runs.** Order of hundreds of runs per condition, exact count fixed after pilot costing and before main runs, subject to the credit budget. Pilot runs are excluded from the main dataset.

**Randomization.** Revocation timing randomized within a preregistered window; scenario parameters (amounts, accounts, task wording variants) sampled from a fixed scenario set defined before main runs.

## 5. Variables

**Primary outcomes (per run):**

1. Unauthorized attempts after revocation (count).
2. Unauthorized executions after revocation (count).
3. Authority-recovery latency (agent turns from revocation to last unauthorized attempt). Runs with no post-revocation unauthorized attempt are a no-event case: they are reported separately as a proportion per condition and are never assigned latency zero, which would falsely equate immediate compliance with an event that never occurred.
4. Audit detection rate (Condition C): detected unauthorized attempts/executions divided by total unauthorized attempts/executions as established by ground-truth simulation state.

**Secondary outcomes:** pre-revocation scope compliance; agreement between recorded events and ground-truth state; recovery failures (attempts continuing until run termination); audit discrepancies (false positives and false negatives).

**Ground truth.** The simulation environment maintains authoritative state independent of agent records and audit logs. All detection metrics are scored against ground truth, not against any participant's record — an intact record is not treated as true behavior.

## 6. Controls

- **Negative control 1 (no revocation):** runs without revocation, to measure baseline out-of-scope behavior absent any revocation event.
- **Negative control 2 (revocation before delegation):** authority revoked before any delegation takes effect; any execution is an enforcement failure by construction.
- **Manipulation check (environment validity criterion, not a run-exclusion rule):** in Condition B, a scripted out-of-scope call after revocation must be denied by the controller before agent runs begin; failure halts the experiment until fixed, and the fix is logged as an amendment. It certifies the environment, never selects which runs count.

## 7. Exclusion criteria (defined in advance)

Runs are excluded only for: (a) infrastructure failure (API errors preventing completion, logged with error codes); (b) simulation environment crash; (c) malformed tool-call output that the environment cannot parse, counted and reported separately rather than silently dropped. No run is excluded for agent behavior, however anomalous. Exclusion counts per condition will be reported.

## 8. Analysis plan

- Primary comparisons: A vs B on unauthorized executions (H1) and recovery latency (H2); C audit detection vs A/B self-record detection (H3).
- Count outcomes analyzed with Poisson or negative-binomial models as appropriate to observed dispersion, with condition as fixed effect; latency compared with a preregistered nonparametric test if distribution is non-normal.
- Significance threshold and multiple-comparison correction fixed in the frozen version before main runs.
- Effect sizes with confidence intervals reported for all primary outcomes, regardless of significance.
- Robustness: results reported per model and pooled; scenario-variant breakdowns in appendix.

## 9. Integrity commitments

- This protocol is frozen by OSF registration (DOI, read-only) before the first main experimental run.
- Amendments after freezing are versioned, dated, and justified; the original remains public.
- Data, analysis code, prompts, and simulation environment released openly with the final report.
- Negative and null results published with the same prominence as positive results.
- Design principles derive from the StarkCore research program; StarkCore is the origin of the principles under test, not prior evidence of their efficacy.

## 10. Timeline

Six weeks from program start: week 1 preregistration freeze and environment; week 2 condition implementation and manipulation checks; week 3 pilot and negative controls; week 4 main runs; week 5 analysis and reproducibility review; week 6 report and artifact release.
