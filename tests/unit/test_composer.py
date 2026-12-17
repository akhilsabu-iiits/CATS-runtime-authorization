import pytest

from cats.decisions import Decision
from cats.factors.base import FACTORS, FactorScore
from cats.scoring.composer import TierConfig, decide

# Illustrative values for testing only; not proposed parameters.
EQUAL = {n: 0.2 for n in FACTORS}


def fs(v):
    return {n: FactorScore(v) for n in FACTORS}


def test_hard_deny_overrides_perfect_score():
    r = decide(fs(1.0), TierConfig(EQUAL, 0.4, 0.8), hard_deny="user prohibition")
    assert r.decision is Decision.DENY


def test_thresholds():
    t = TierConfig(EQUAL, 0.4, 0.8)
    assert decide(fs(0.9), t).decision is Decision.ALLOW
    assert decide(fs(0.6), t).decision is Decision.STEP_UP
    assert decide(fs(0.1), t).decision is Decision.DENY


def test_missing_factor_is_conservative():
    f = fs(1.0)
    f["history"] = None
    r = decide(f, TierConfig(EQUAL, 0.4, 0.95))
    assert r.decision is Decision.STEP_UP  # 0.8 < 0.95


def test_min_gate_blocks_allow():
    t = TierConfig(EQUAL, 0.4, 0.5, min_gate={"criticality": 0.5})
    f = fs(0.9)
    f["criticality"] = FactorScore(0.2)
    assert decide(f, t).decision is not Decision.ALLOW


def test_invalid_weights_rejected():
    with pytest.raises(ValueError):
        TierConfig({**EQUAL, "intent": 0.9}, 0.4, 0.8)


def test_factor_range_checked():
    with pytest.raises(ValueError):
        FactorScore(1.5)
