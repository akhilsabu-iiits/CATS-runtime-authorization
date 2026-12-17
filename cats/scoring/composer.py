"""Score composer: hard policy rules first, then a tier-weighted score with a minimum gate.

Weights, floors and thresholds are supplied by the caller (see ``configs/tiers.yaml``); this
module asserts no numerical values. They are design parameters calibrated in later phases.
"""

from __future__ import annotations

from dataclasses import dataclass

from cats.decisions import Decision, ExplanationRecord
from cats.factors.base import FACTORS, FactorScore


@dataclass(frozen=True)
class TierConfig:
    weights: dict[str, float]  # one weight per factor, non-negative, summing to 1
    tau_low: float
    tau_high: float
    min_gate: dict[str, float] | None = None  # per-factor floor for high and critical tiers

    def __post_init__(self) -> None:
        if set(self.weights) != set(FACTORS):
            raise ValueError("weights must cover exactly the five factors")
        if any(w < 0 for w in self.weights.values()) or abs(sum(self.weights.values()) - 1) > 1e-9:
            raise ValueError("weights must be non-negative and sum to 1")
        if not 0 <= self.tau_low <= self.tau_high <= 1:
            raise ValueError("require 0 <= tau_low <= tau_high <= 1")
        for name, floor in (self.min_gate or {}).items():
            if name not in FACTORS or not 0 <= floor <= 1:
                raise ValueError(f"invalid minimum-gate entry: {name}={floor}")


def decide(
    factors: dict[str, FactorScore | None],
    tier: TierConfig,
    hard_deny: str | None = None,
) -> ExplanationRecord:
    """Return the decision and its explanation for one proposed action."""
    if hard_deny is not None:
        return ExplanationRecord(Decision.DENY, None, {}, (f"hard policy rule: {hard_deny}",))

    reasons: list[str] = []
    values: dict[str, float] = {}
    for name in FACTORS:
        f = factors.get(name)
        if f is None:  # missing evidence is treated conservatively
            values[name] = 0.0
            reasons.append(f"{name}: missing, scored 0")
        else:
            values[name] = f.s
    score = sum(tier.weights[n] * values[n] for n in FACTORS)

    if tier.min_gate:
        for name, floor in tier.min_gate.items():
            if values[name] < floor:
                reasons.append(f"{name} below its floor")
                return ExplanationRecord(
                    Decision.STEP_UP if score >= tier.tau_low else Decision.DENY,
                    score,
                    values,
                    tuple(reasons),
                )
    if score >= tier.tau_high:
        decision = Decision.ALLOW
    elif score >= tier.tau_low:
        decision = Decision.STEP_UP
    else:
        decision = Decision.DENY
    reasons.append(f"score {score:.3f} against thresholds")
    return ExplanationRecord(decision, score, values, tuple(reasons))
