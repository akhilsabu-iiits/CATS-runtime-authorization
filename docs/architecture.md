# Architecture

## Components

| Component | Responsibility |
|---|---|
| Policy enforcement point (PEP) | MCP middleware that intercepts every tool call before execution |
| Policy decision point (PDP) | Evaluates hard rules and the CATS score, returns a decision |
| Factor evaluators | Produce `s_I`, `s_D`, `s_C`, `s_H`, `s_R`, each with drift and an explanation |
| Scope engine | Computes the effective scope as a lattice meet of template, bindings, delegation and clamps |
| Delegation chain | Parses human, workflow and agent delegation, with depth limit and decay per hop |
| Drift monitors | Intent, privilege and context drift; epsilon and 2*epsilon triggers |
| History ledger | Append-only, hash-chained compliance record per agent instance |
| Audit log | One explanation record per decision |

## Per-call decision sequence

1. Hard policy and organization rules; a deny ends the sequence.
2. Resolve the effective scope (role template, bindings, delegation).
3. Drift detectors: above epsilon shrink the scope; above 2*epsilon shrink and step up.
4. Tier-weighted score with a minimum gate for high and critical tiers.
5. Compare with thresholds: ALLOW, STEP_UP or DENY (DOWNGRADE optional).
6. Write the explanation record and update the history ledger.

## Design rules

- Hard policy rules, identity mismatch, out-of-scope actions and user restrictions override the score.
- Degrading any factor can only keep or shrink the permitted scope, never enlarge it (property-tested).
- Missing factor values are treated conservatively.
- Every decision carries a human-readable explanation.

Source of truth: report Sections 3.1 to 3.3.
