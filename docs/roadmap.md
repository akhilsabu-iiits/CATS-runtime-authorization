# Roadmap

| Phase | Deliverables | Status |
|---|---|---|
| 0. Literature review | Report, research gaps, method, evaluation design | Done |
| 1. Specification | Formal factor and scoring definitions; thresholds protocol; threat model; evaluation plan | Planned |
| 2. Implementation | Capability lattice and scope resolver; scoring and decision logic; MCP enforcement point; factor evaluators; baseline authorizers behind one interface | Planned |
| 3. Evaluation | Benchmark adapters; experiments E1-E10; two-round adaptive-attacker protocol | Planned |
| 4. Reporting | Analysis against baselines; threats to validity; final report | Planned |

First code milestones: `cats/scope/lattice.py` with property tests, `cats/decisions.py`, `cats/scoring/composer.py`.
