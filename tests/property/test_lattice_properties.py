from hypothesis import given
from hypothesis import strategies as st

from cats.scope.lattice import Capability, meet, scope_leq, scope_meet
from cats.scoring.shrinkage import clamp_sensitivity

cap = st.builds(
    Capability,
    st.sampled_from(["read", "write"]),
    st.sampled_from(["mail", "mail/inbox", "mail/inbox/a", "files", "files/hr"]),
    st.integers(0, 4),
)
scope = st.frozensets(cap, max_size=4)


@given(cap, cap)
def test_meet_commutative(a, b):
    assert meet(a, b) == meet(b, a)


@given(cap, cap)
def test_meet_never_grants_more(a, b):
    m = meet(a, b)
    if m is not None:
        assert m.leq(a) and m.leq(b)


@given(cap)
def test_meet_idempotent(a):
    assert meet(a, a) == a


@given(scope, scope, scope)
def test_scope_meet_associative(x, y, z):
    assert scope_meet(scope_meet(x, y), z) == scope_meet(x, scope_meet(y, z))


@given(scope, scope)
def test_scope_meet_below_operands(x, y):
    m = scope_meet(x, y)
    assert scope_leq(m, x) and scope_leq(m, y)


@given(scope, st.integers(0, 4), st.integers(0, 4))
def test_degrading_factor_never_grows_scope(s, a, b):
    lo, hi = min(a, b), max(a, b)
    assert scope_leq(clamp_sensitivity(s, lo), clamp_sensitivity(s, hi))
    assert scope_leq(clamp_sensitivity(s, hi), s)
