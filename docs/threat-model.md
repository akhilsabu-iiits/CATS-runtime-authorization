# Threat model

**Adversaries**

- A1: external party planting instructions in retrieved content (indirect prompt injection)
- A2: malicious or compromised tool or tool server (tool poisoning)
- A3: poisoned agent memory or knowledge base
- A4: careless or malicious user requesting over-privileged actions
- A5: adaptive attacker who knows the authorization design

**Assets:** customer and personal data, credentials and secrets, identity and administrative accounts, cloud resources and network configuration.

**Trust assumptions:** the enforcement layer, policy store and logs are trusted and not reachable by the agent; the language model and all retrieved content are untrusted.

**Out of scope:** model jailbreak resistance, training-time backdoors, host or operating-system compromise, physical attacks.

Source of truth: report Section 3.2.2.
