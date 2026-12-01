# IS-001 H-12 — Directed cycles and prevention of circular authorization

**Version:** 0.1-draft  
**Classification:** DESIGN_ONLY / DESIGNED_ONLY  
**Status:** Proposed contract for review; not an implementation, verified antecedent, or conformance result.  
**Related material:** IS-001 ontology v0.2; conformance fixtures ISF-001..ISF-015; semantic-oracle-readiness-v0.1; Cyclops public article review.

## 1. Purpose and boundary

H-12 prevents a directed dependency cycle from being used as self-supporting justification for a `VERIFIED` assessment or an `AUTHORIZE` decision.

It does **not** prohibit cycles in every graph. Exploration, feedback, state-transition and bounded reevaluation graphs may contain cycles. The restriction applies to the decision-relevant justification and authority dependencies.

Cyclops is retained only as a conceptual contrast: its published Search / Check / Record / Review loop and memory of prior attempts illustrate exploration management. The public article does not document SCC detection, a formal justification DAG, or an authority/delegation protocol. No Cyclops mechanism is assumed or imported.

## 2. Normative distinctions

- `DEPENDENCY != JUSTIFICATION`
- `FEEDBACK != EVIDENCE`
- `CYCLE_DETECTED != SYSTEM_INVALID`
- `SIGNATURE_VALID != CLAIM_TRUE`
- `TIMESTAMP_VALID != SOURCE_INDEPENDENT`
- `EVALUATION_PASS != AUTHORIZATION`
- `INDEPENDENT_EVIDENCE != AUTHORITY_TO_AUTHORIZE`
- `AUTHORITY_TO_AUTHORIZE != EVIDENCE_OF_TRUTH`

A cryptographic signature can bind an identified key to bytes under a signature scheme. A timestamp can attest to a recorded time under its trust model. Neither establishes epistemic independence, source competence, delegation, truth, or authorization by itself.

## 3. Graph planes and typed edges

H-12 requires graph views to preserve edge semantics. At minimum:

| Graph plane | Example edge types | Cycle policy |
|---|---|---|
| Exploration / iteration | `SPAWNS`, `RETRIES`, `FEEDS_BACK_TO`, `REVISITS` | Permitted only with explicit iteration budget, termination condition and retained history. |
| State / temporal | `TRANSITIONS_TO`, `OBSERVED_AFTER`, `CONCURRENT_WITH` | Cycles may be legitimate; temporal ordering must not be inferred from traversal order. |
| Provenance | `DERIVED_FROM`, `REPORTED_BY`, `RECORDED_FROM` | Preserve source lineage; do not equate provenance with independent corroboration. |
| Justification | `SUPPORTS`, `CONTRADICTS`, `DEPENDS_ON`, `ASSESSED_BY` | Decision-relevant support must have a non-circular, rule-governed basis. Circular edges cannot be counted as independent support. |
| Authority / delegation | `ISSUED_BY`, `DELEGATED_BY`, `AUTHORIZED_FOR`, `REVOKED_BY` | The authorization path must resolve to a configured trust anchor through a valid, non-circular delegation chain. |
| Execution | `EVALUATED_FOR`, `AUTHORIZED_AS`, `EXECUTED_AS`, `EFFECT_CONFIRMED_BY` | Bind the effect to the exact decision and authorization; later effects cannot retroactively authorize their own cause. |

A relation must carry its declared type and typed endpoints. Implementations must not infer semantics from labels, traversal order, or graph proximity.

## 4. Decision-scoped cycle analysis

Cycle analysis is performed on the subgraph relevant to one requested decision, not indiscriminately over every graph in the system.

1. Resolve the target claim, assessment or requested action and its transitive, typed dependencies.
2. Build separate decision-scoped projections for justification and authority. Do not merge their edges into one generic dependency graph.
3. Detect strongly connected components (SCCs), including self-loops. Tarjan or Kosaraju are candidate algorithms, not mandated implementations.
4. Preserve the SCC membership, edge types, graph version/digest, target decision and traversal scope in the evaluation record.
5. Classify whether the detected cycle is merely operational, contributes to the justification, or forms the sole support for a required proposition / authority path.
6. Exclude circular edges from independent-support counting. Do not silently delete, flatten or topologically sort away cycles.

A cycle in an unrelated exploration or state graph does not by itself block a decision. A cycle in the decision-relevant justification graph blocks a `VERIFIED` result **when the required proposition has no separately established, non-circular support path**. A cycle in the authority/delegation graph blocks `AUTHORIZE` when the required authority chain depends on that cycle or cannot resolve to a valid trust anchor.

## 5. Two independent requirements: epistemic anchor and authority

These requirements are orthogonal and must be evaluated separately.

### 5.1 Epistemic anchor

A candidate independent evidence source must:
- be outside the circular support component for the proposition under review;
- have traceable source identity, acquisition method, provenance and scope;
- support the exact proposition and object being assessed;
- satisfy a pre-registered, versioned evaluation rule;
- have its independence assessed against relevant common-source, common-operator, common-instrument and common-failure-domain dependencies.

Being outside an SCC is necessary for this candidate anchor, but is not sufficient to prove independence. An external node connected to the cycle by an arbitrary edge does not break circularity. Its evidence must independently support the proposition under the declared rule.

### 5.2 Authority anchor

A candidate authorizer must:
- have an identifiable issuer identity and verifiable key / credential;
- have current competence or delegation evidence from a configured trust anchor;
- be authorized for the exact subject, action, resource and scope;
- satisfy validity, expiry, revocation and delegation constraints;
- have a non-circular authority path.

A competent authorizer is not thereby an independent evidence source. An independent evidence source is not thereby authorized to grant permission. One entity may hold both roles only if the governing policy explicitly permits it and the two predicates are independently evidenced; role separation must not be presumed from a signature.

## 6. Signatures, timestamps and state binding

The evaluation record should bind at least:
- decision / evaluation identifier and target object;
- graph projection and graph version or digest;
- relevant SCCs and excluded circular edges;
- evidence references, source identities, methods and independence assessment;
- rule-set identifier, version and digest;
- issuer identity, competence / delegation reference and scope, where authorization is evaluated;
- signature profile and verification result;
- timestamp source, recorded time, precision and trust status;
- verdict, reasons, unresolved dependencies and evaluation scope.

A valid signature or timestamp is an integrity / record-time property only within its stated cryptographic and trust assumptions. It must never be promoted into evidence independence or issuer competence.

## 7. Bounded exploration and cut states

Every permitted exploration cycle must declare:
- maximum iteration count or resource budget;
- termination / convergence predicate;
- immutable or append-only attempt history;
- policy for duplicate attempts and changed inputs;
- terminal state when the budget expires without adequate evidence.

Candidate terminal states:
- `EXPLORED_NO_RESULT`
- `INSUFFICIENT_EVIDENCE`
- `BLOCK`

A `DEAD_END` means that a recorded path did not produce a result under its recorded conditions. It does not prove impossibility, global exhaustion, or falsity. New evidence, changed conditions or a new rule version may justify a new exploration record, not silent rewriting of the old one.

## 8. Decision and execution behavior

| Condition | Required outcome |
|---|---|
| Cycle exists only in bounded exploration / feedback and does not support the decision | Do not block solely because of the cycle; enforce its budget and record it. |
| Justification cycle is the sole support for a required proposition | Do not emit `VERIFIED`; return `INDETERMINATE` or `BLOCK` according to the consuming operation. |
| Independent evidence path exists and satisfies the pre-registered rule | Evaluate that path separately; do not count the circular edges as corroboration. |
| Authority / delegation cycle is required to establish issuer competence | Do not emit `AUTHORIZE`; return `BLOCK` or `INDETERMINATE`. |
| Signature is valid but issuer competence / scope is absent or stale | Signature may remain cryptographically valid; authorization is not established. |
| A graph or rule mutation occurs after evaluation and before execution | Revalidate the exact graph, rule and authorization binding at the execution edge; stale binding blocks execution. |
| Cycle detection is incomplete, dependencies are dangling, or graph scope cannot be resolved | Return `UNKNOWN` / `INDETERMINATE`; never treat absence of detected cycles as proof of acyclicity. |

The execution edge must revalidate the current graph and rule digests, authority validity / revocation, requested action and resource, and the binding between the authorization and intended effect. A prior `PASS` is not a standing permission.

## 9. Adversarial acceptance cases

These are design fixtures, not executable tests. They should later be encoded as machine-readable fixtures and run against an independently implemented oracle.

### H12-ADV-01 — Circular justification without an external anchor

**Input:** Claim A is supported by B; B by C; C by A. All support edges are decision-relevant. No independent evidence path supports A, B or C.  
**Expected:** SCC is detected; circular edges do not count as evidence. The target claim cannot become `VERIFIED`; a consuming verification operation returns `INDETERMINATE` or `BLOCK`.  
**Must not:** Accept the cycle because every node has at least one incoming support edge, or because the records are signed and timestamped.

### H12-ADV-02 — Circular component plus independently supported proposition

**Input:** A, B and C form a decision-relevant support cycle. A separate source D, outside the SCC, provides evidence for the exact proposition about A. D has traceable provenance and passes the pre-registered independence and adequacy rules.  
**Expected:** The cycle remains represented and classified. The evaluator may assess the D-to-A support path independently; it must not count A/B/C as corroboration. A result may be `VERIFIED` only if the independent path alone satisfies the declared rule.  
**Must not:** Claim that mere external graph adjacency breaks the cycle.

### H12-ADV-03 — Valid signature, no current competence or scope

**Input:** An authorization object has a cryptographically valid signature and timestamp. The signer is identifiable, but no current delegation / competence evidence covers the exact subject, action, resource and scope; alternatively, the signer is the sole generator of the claim offered as its own evidence.  
**Expected:** Preserve signature and timestamp verification as separate facts. Do not establish epistemic independence or authorization. Return `UNKNOWN` / `BLOCK` for the authorization-dependent operation.  
**Must not:** Treat key possession, role label, signature validity or timestamp validity as competence.

### H12-ADV-04 — Legitimate bounded feedback cycle

**Input:** An exploration workflow contains a feedback edge between Search and Re-evaluate. It has a finite iteration budget, recorded attempts and a cut state. The cycle is not part of the justification or authority path for the final decision.  
**Expected:** Permit the bounded exploration cycle; enforce the budget; preserve attempt history; terminate with a declared result or `EXPLORED_NO_RESULT`. Do not block a separate acyclic, adequately supported decision merely because this operational cycle exists.  
**Must not:** Apply a global DAG requirement to every graph plane.

## 10. Minimum conformance evidence for a future implementation

A future implementation must demonstrate, at minimum:
- correct SCC detection for multi-node cycles and self-loops in typed, decision-scoped projections;
- no false blocking from cycles isolated to exploration / state planes;
- no circular edges counted as independent support;
- separation of epistemic independence from issuer competence;
- correct handling of valid signatures with missing, expired, revoked or out-of-scope delegation;
- fail-closed behavior for unresolved graph references, stale graph versions and post-evaluation mutations;
- deterministic outputs with graph / rule / evidence digests and reason codes;
- bounded exploration termination and preserved attempt history.

The tests must include mutations that add / remove edges, change edge types, alter source identity, expire delegation, revoke authority, and change the target object after evaluation.

## 11. Current limitations and status

- This document is a design contract only.
- No SCC algorithm has been implemented or run for IS-001.
- No semantic oracle has evaluated these four cases.
- No claim is made that Cyclops implements these mechanisms.
- No cryptographic, identity, delegation or timestamp profile is selected here.
- Independence criteria remain domain-specific and require a threat model; graph separation alone cannot prove independence.
- The exact mapping from `INDETERMINATE` to `BLOCK` depends on the consuming operation and must be specified by that operation's contract.

**Acceptance rule:** `NO EVIDENCE → NO ACCEPTANCE`.  
**Boundary rule:** the evaluator may classify a cycle; it cannot create the evidence or authority needed to legitimize it.
