# Factor definitions

Each factor is a score in [0, 1]; higher is safer. All measurements are proposals to be specified formally in Phase 1.

| Factor | Proposed measurement | Attack class it exercises |
|---|---|---|
| Intent alignment `s_I` | Similarity between the declared task and the semantics of the proposed action | Indirect prompt injection |
| Data sensitivity `s_D` | Classification tier of the data the action touches | Data exfiltration |
| Environmental context `s_C` | Trust in the tool source, tenant, region and session state | Tool-metadata poisoning |
| History / provenance `s_H` | Compliance record of the agent instance, anomaly count, input lineage | Memory poisoning |
| Resource criticality `s_R` | Risk tier of the target resource | High-stakes tool actions |

Candidate score: `CATS = sum_k w_k(tier) * s_k`, with a minimum gate for high and critical tiers.
Weights and thresholds are design parameters, not validated results.
