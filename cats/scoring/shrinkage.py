"""Scope shrinkage: a degraded factor can only keep or shrink the permitted scope."""

from __future__ import annotations

from cats.scope.lattice import Capability


def clamp_sensitivity(scope: frozenset[Capability], level: int) -> frozenset[Capability]:
    """Cap every capability's maximum sensitivity at ``level`` (never raises it)."""
    return frozenset(Capability(c.action, c.resource, min(c.max_sensitivity, level)) for c in scope)
