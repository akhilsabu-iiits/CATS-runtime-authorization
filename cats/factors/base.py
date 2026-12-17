"""Common return type of every factor evaluator."""

from __future__ import annotations

from dataclasses import dataclass

FACTORS = ("intent", "sensitivity", "context", "history", "criticality")


@dataclass(frozen=True)
class FactorScore:
    """A factor score in [0, 1] (higher is safer), its drift, and a short explanation."""

    s: float
    drift: float = 0.0
    explanation: str = ""

    def __post_init__(self) -> None:
        if not (0.0 <= self.s <= 1.0):
            raise ValueError(f"factor score must be in [0, 1], got {self.s}")
        if self.drift < 0.0:
            raise ValueError("drift must be non-negative")
