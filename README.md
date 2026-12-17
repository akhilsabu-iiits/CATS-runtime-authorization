<div align="center">

# CATS: Context-Aware Trust Score

**Runtime authorization for autonomous AI agents**

[![CI](https://github.com/akhilsabu-iiits/CATS-runtime-authorization/actions/workflows/ci.yml/badge.svg)](https://github.com/akhilsabu-iiits/CATS-runtime-authorization/actions/workflows/ci.yml)
![Status](https://img.shields.io/badge/status-design%20phase-orange)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

*M.Tech Cybersecurity, IIIT Sri City*

</div>

---

## Overview

AI agents that call tools (email, files, databases, cloud APIs) can be steered by untrusted content such as
retrieved documents, tool metadata or poisoned memory. Static access control (RBAC, ABAC) says what a
principal may do *in general*, not whether **this specific action** fits what the user asked for.

**CATS** is a runtime authorization layer that sits at the tool-call boundary. For every proposed action it:

1. checks hard policy rules first (they always override the score);
2. scores the action on five factors, each in [0, 1] where higher is safer;
3. returns a decision with a human-readable explanation.

| Factor | Symbol | Question it answers |
|---|---|---|
| Intent alignment | `s_I` | Does the action fit the declared task? |
| Data sensitivity | `s_D` | How sensitive is the data touched? |
| Environmental context | `s_C` | Is the tool source, tenant and session trustworthy? |
| History / provenance | `s_H` | Has this agent instance behaved consistently? |
| Resource criticality | `s_R` | How risky is the target resource? |

| Outcome | Meaning |
|---|---|
| `ALLOW` | Execute, with a time-limited, budgeted capability |
| `STEP_UP` | Ask a human to approve |
| `DENY` | Block the call |
| `DOWNGRADE` | *(optional)* Grant a narrower capability; tested by ablation |

## Project status

> **Design phase, early scaffolding.** The core interfaces are drafted and tested (decision outcomes, capability
> lattice, score composer, shrinkage); all other modules are documented stubs. There is no end-to-end
> implementation and there are **no experimental results yet**. Weights and thresholds are unvalidated
> design parameters, and the tests use illustrative values only.

| Phase | Scope | Status |
|---|---|---|
| Literature review and design | 17 core studies, research gaps, method, evaluation plan | Done ([report](docs/CATS_Literature_Review_Report.pdf)) |
| 1. Specification | Formal factor definitions, scoring, thresholds, threat model | Planned |
| 2. Implementation | Scope lattice, scoring, MCP enforcement point, baselines | Started: lattice, decisions, composer, shrinkage (13 tests) |
| 3. Evaluation | Benchmarks, experiments E1-E10, adaptive attacker | Planned |
| 4. Reporting | Results, threats to validity, final report | Planned |

See [docs/roadmap.md](docs/roadmap.md).

## Architecture

```mermaid
flowchart LR
    U[User] --> A[AI agent<br/>untrusted]
    A -->|proposed tool call| PEP[Policy enforcement point<br/>MCP middleware]
    PEP --> PDP[Decision point]
    subgraph PDP_[CATS decision point]
        H[Hard policy rules] --> C[Score composer]
        F[Five factor evaluators] --> C
        S[Scope engine] --> C
        L[(History ledger)] --> F
    end
    PDP --> H
    C --> D{Decision}
    D -->|ALLOW| T[Tools and data]
    D -->|STEP_UP| HU[Human approver]
    D -->|DENY| X[Blocked]
    C --> AU[(Audit log<br/>explanation record)]
```

The enforcement point intercepts every tool call before execution; the agent cannot bypass it.
Details: [docs/architecture.md](docs/architecture.md).

## Repository layout

```
.
├── cats/                  Core library
│   ├── factors/           The five factor evaluators
│   ├── scope/             Capability lattice, role templates, scope bindings
│   ├── delegation/        Delegation chain with depth limit and decay
│   ├── drift/             Intent, privilege and context drift monitors
│   ├── scoring/           Score composer and shrinkage
│   ├── decisions.py       Decision outcomes and explanation record
│   ├── ledger.py          Append-only, hash-chained history ledger
│   ├── audit.py           Explanation emission (JSON)
│   └── server.py          MCP middleware enforcement point
├── baselines/             The nine baselines: RBAC, ABAC, task-scoped, capability, rule-based, score-based, CaMeL-style, no defence, agent refusal
├── adapters/              AgentDojo, InjecAgent, ASB, MCPTox, ToolEmu
├── attacker/              Adaptive white-box attacker (two rounds)
├── scale/                 Scale harness and benchmarks
├── evaluation/            Experiments E1-E10, statistics, table generation
├── configs/               Risk tiers and example role templates
├── tests/                 Unit, property and integration tests
├── results/               JSON outputs written by scripts, never by hand
└── docs/                  Threat model, factors, evaluation plan, architecture, roadmap, report
```

## Evaluation plan

- **Benchmarks:** AgentDojo, InjecAgent, Agent Security Bench, MCPTox, ToolEmu.
- **Baselines (9):** RBAC, ABAC, task-scoped, capability-based, rule-based runtime, score-based (PRISM-style),
  CaMeL-style control, no defence, agent self-refusal.
- **Adaptive attacker:** white-box, two rounds (frozen configuration, then patched and re-adapted).
- **Metrics:** attack success, benign utility, false-allow and false-block rates, approval burden,
  latency, explanation quality.
- **Reproducibility:** every reported number is written to `results/*.json` by a script; no manual numbers.

Full plan: [docs/evaluation-plan.md](docs/evaluation-plan.md).

## Getting started

```bash
git clone https://github.com/akhilsabu-iiits/CATS-runtime-authorization.git
cd CATS-runtime-authorization
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make test
```

Requires Python 3.11 or newer. Available `make` targets: `install`, `test`, `lint`, `format`.

## Documentation

| Document | Content |
|---|---|
| [Literature review report](docs/CATS_Literature_Review_Report.pdf) | Full report (43 pages) |
| [Architecture](docs/architecture.md) | Components and decision sequence |
| [Threat model](docs/threat-model.md) | Adversaries, assets, assumptions |
| [Factor definitions](docs/factor-definitions.md) | The five factors |
| [Evaluation plan](docs/evaluation-plan.md) | Benchmarks, baselines, experiments |
| [Roadmap](docs/roadmap.md) | Phases and deliverables |

## Citation

If you use this work, please cite it using [CITATION.cff](CITATION.cff).

## Team

| Name | Role |
|---|---|
| Akhil Sabu | Author |
| Christy Babu | Author |
| Dr. Jayakumar Suraj Lachure | Guide |

## License

[MIT](LICENSE)
