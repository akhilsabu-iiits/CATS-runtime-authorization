import pytest

from cats.decisions import Decision
from cats.factors.base import FACTORS, FactorScore
from cats.scope.lattice import Capability, meet
from cats.scoring.composer import TierConfig, decide

W = {n: 0.2 for n in FACTORS}


def test_prefix_respects_path_boundary():
    a = Capability("read", "files/hr", 2)
    b = Capability("read", "files/hr2", 2)
    assert meet(a, b) is None
    assert not b.leq(a)


def test_child_path_is_narrower():
    parent = Capability("read", "files", 3)
    child = Capability("read", "files/hr", 2)
    assert meet(parent, child) == child


def test_empty_hard_deny_reason_still_denies():
    f = {n: FactorScore(1.0) for n in FACTORS}
    assert decide(f, TierConfig(W, 0.4, 0.8), hard_deny="").decision is Decision.DENY


def test_nan_score_rejected():
    with pytest.raises(ValueError):
        FactorScore(float("nan"))


def test_unknown_min_gate_factor_rejected():
    with pytest.raises(ValueError):
        TierConfig(W, 0.4, 0.8, min_gate={"bogus": 0.5})


def test_empty_factor_dict_is_denied():
    assert decide({}, TierConfig(W, 0.4, 0.8)).decision is Decision.DENY
