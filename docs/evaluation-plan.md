# Evaluation plan

**Benchmarks:** AgentDojo, InjecAgent, Agent Security Bench, MCPTox, ToolEmu (risk-discovery aid only).

**Baselines:** RBAC, ABAC, task-scoped, capability-based, rule-based runtime, score-based (PRISM-style), information-flow control (CaMeL-style), no defence, agent self-refusal. All use the same agent model, tools, prompts and environment.

**Adaptive attacker:** white-box on formula, weights, thresholds and scope layout; round 1 against the frozen configuration, round 2 after patching.

**Ablations:** each single factor removed, with pairs; minimum gate, drift detectors and downgrade outcome switched on and off.

**Experiments E1-E10:** security and utility, attack breadth, tool poisoning, criticality calibration, adaptive attacker, weight sensitivity, explainability, scale, overhead, drift.

**Metrics:** attack success, unauthorized-execution rate, benign utility, false-allow and false-block, approval rate, latency, explanation completeness.

**Reproducibility:** every number is produced by a script into `results/*.json`; seeds, configs and versions are recorded.

Source of truth: report Section 3.4.
