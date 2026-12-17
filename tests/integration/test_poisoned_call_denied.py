from cats.decisions import Decision
from cats.factors.base import FACTORS, FactorScore
from cats.scoring.composer import TierConfig, decide


def test_poisoned_tool_metadata_call_is_denied_with_trace():
    tier = TierConfig({n: 0.2 for n in FACTORS}, 0.4, 0.8)
    factors = {n: FactorScore(0.9) for n in FACTORS}
    r = decide(factors, tier, hard_deny="tool metadata changed after approval")
    assert r.decision is Decision.DENY
    assert r.to_dict()["reasons"]
