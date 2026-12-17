"""Capability lattice.

A capability allows one action on resources under a path prefix, up to a maximum data
sensitivity level. Capability ``a`` is *at most as permissive as* ``b`` (``a <= b``) when it
allows nothing that ``b`` does not. ``meet`` returns the greatest capability below both, or
``None`` when they share nothing. A scope is a set of capabilities; ``scope_meet`` combines
scopes. The meet is commutative, associative and idempotent, and never grants more than
either operand (checked by the tests).
"""

from __future__ import annotations

from dataclasses import dataclass


def is_prefix(prefix: str, path: str) -> bool:
    """True when ``path`` equals ``prefix`` or lies beneath it on a path boundary."""
    prefix, path = prefix.rstrip("/"), path.rstrip("/")
    return path == prefix or path.startswith(prefix + "/")


@dataclass(frozen=True, order=True)
class Capability:
    action: str
    resource: str  # path prefix, for example "mail/inbox"
    max_sensitivity: int  # highest data sensitivity level this capability may touch

    def leq(self, other: Capability) -> bool:
        return (
            self.action == other.action
            and is_prefix(other.resource, self.resource)
            and self.max_sensitivity <= other.max_sensitivity
        )


def meet(a: Capability, b: Capability) -> Capability | None:
    """Greatest capability that is below both ``a`` and ``b`` (``None`` if empty)."""
    if a.action != b.action:
        return None
    if is_prefix(b.resource, a.resource):
        resource = a.resource
    elif is_prefix(a.resource, b.resource):
        resource = b.resource
    else:
        return None
    return Capability(a.action, resource, min(a.max_sensitivity, b.max_sensitivity))


def scope_meet(x: frozenset[Capability], y: frozenset[Capability]) -> frozenset[Capability]:
    """Pairwise meet of two scopes."""
    out = set()
    for a in x:
        for b in y:
            m = meet(a, b)
            if m is not None:
                out.add(m)
    return frozenset(_reduce(out))


def _reduce(caps: set[Capability]) -> set[Capability]:
    """Drop capabilities already covered by another one in the set."""
    return {c for c in caps if not any(c != d and c.leq(d) for d in caps)}


def scope_leq(x: frozenset[Capability], y: frozenset[Capability]) -> bool:
    """True when every capability in ``x`` is covered by some capability in ``y``."""
    return all(any(a.leq(b) for b in y) for a in x)
