# Forensic-capability and attack/failure coding codebook

## Five core forensic capabilities

Each core study is coded **Y**, **P**, or **N** for five capabilities.

### Provenance / lineage
- **Y:** explicit evaluated or formally specified origin/derivation tracking across relevant memory transformations.
- **P:** useful source/origin/derivation information exists but coverage is incomplete or not maintained as a dedicated mechanism.
- **N:** no dedicated provenance/lineage support is evidenced.

### Source attribution
- **Y:** explicit mechanism/evidence identifies the responsible source, principal, or origin and supports the relevant transformation path.
- **P:** source/identity information is exposed but attribution is incomplete or indirect.
- **N:** no dedicated attribution support is evidenced.

### Causal reconstruction
- **Y:** controlled, interventional, counterfactual, or mechanistically checkable evidence links persistent memory to a later decision/action.
- **P:** association, retrieval, ablation, influence, or intermediate evidence exists but does not establish the full causal criterion.
- **N:** no dedicated memory-to-action causal evidence is provided.

### Blast-radius analysis
- **Y:** systematic enumeration or tracing of affected derived/shared/cached/peer-agent state or consequences is evaluated or formally specified.
- **P:** propagation/scope evidence exists but is incomplete.
- **N:** no dedicated affected-state scoping mechanism is evidenced.

### Recovery
- **Y:** evaluated/formally specified rollback, revocation, repair, or forgetting includes post-recovery validation, residual-influence testing, or equivalent assurance.
- **P:** a recovery/repair mechanism exists but assurance is incomplete.
- **N:** no dedicated evaluated recovery support is evidenced.

## Forensic-effect coding for attack/failure studies

For all 40 attack/failure studies, six forensic effects are coded as:

- **D:** demonstrated/evaluated in the study.
- **I:** inferable from the mechanism but not directly evaluated.
- **N:** not evidenced.

The dimensions are trace-preserving, trace-poor, provenance-laundering, evidence-deleting, log-flooding, and rollback-concealment.

## MEIRC mapping

Attack/failure studies are additionally mapped to eight incident-evidence layers:

1. source/acquisition
2. formation
3. persistence
4. retrieval
5. decision
6. action
7. propagation
8. recovery

Layer codes use **Y/P/N** for explicit/partial/absent evidence. A separate cumulative causal-confidence level is recorded where supported.
