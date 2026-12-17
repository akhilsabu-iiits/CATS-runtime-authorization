# CATS: Context-Aware Runtime Authorization for Autonomous AI Agents

M.Tech Cybersecurity, IIIT Sri City. Authors: Akhil Sabu, Christy Babu. Guide: Dr. Jayakumar Suraj Lachure.

This repository holds the code for the **Context-Aware Trust Score (CATS)**, a runtime authorization layer
that sits at the tool-call boundary of an AI agent. It scores each proposed action on five factors
(intent, data sensitivity, environmental context, history/provenance, resource criticality), applies hard
policy rules first, and returns **ALLOW**, **STEP-UP** (human approval) or **DENY** (optional **DOWNGRADE**).

## Status

The minor project (this semester) is the literature review and design, documented in the report
*A Context-Aware Runtime Authorization Framework for Secure Autonomous AI Agents*.
**This repository is the planned layout only: modules are stubs.** Implementation and experiments
are the major project (next semester). The weights and thresholds are unvalidated design parameters,
and no results exist yet.

## Layout

| Path | Purpose |
|---|---|
| `cats/factors/` | The five factor evaluators |
| `cats/scope/`, `cats/delegation/` | Capability lattice, scope bindings, delegation chain |
| `cats/drift/`, `cats/scoring/` | Drift monitors, score composer, shrinkage |
| `cats/server.py` | MCP middleware enforcement point |
| `adapters/` | AgentDojo, InjecAgent, ASB, MCPTox, ToolEmu |
| `baselines/` | RBAC, ABAC, task-scoped, capability, rule-based, score-based, no defence |
| `attacker/` | Adaptive white-box attacker (two rounds) |
| `evaluation/`, `results/` | Experiments E1-E10; results are JSON written by scripts, never typed by hand |
| `tests/` | Unit, property and integration tests |

## Plan

1. Specification  2. Implementation  3. Evaluation  4. Reporting (see the report, Section 5.1).
