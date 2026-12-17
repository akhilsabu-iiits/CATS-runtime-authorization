"""Decision outcomes and the explanation record returned for every authorization decision."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Decision(str, Enum):
    """Outcome of one authorization decision."""

    ALLOW = "ALLOW"
    DOWNGRADE = "DOWNGRADE"  # optional: grant a narrower capability than requested
    STEP_UP = "STEP_UP"  # require human approval
    DENY = "DENY"


@dataclass(frozen=True)
class ExplanationRecord:
    """Human-readable, serializable account of why a decision was made."""

    decision: Decision
    score: float | None
    factors: dict[str, float] = field(default_factory=dict)
    reasons: tuple[str, ...] = ()

    def to_dict(self) -> dict:
        return {
            "decision": self.decision.value,
            "score": self.score,
            "factors": dict(self.factors),
            "reasons": list(self.reasons),
        }
