import pytest

from researchkit import (
    Claim,
    Grade,
    MoatScore,
    Risk,
    Scenario,
    grade_document,
    implied_upside,
    moat_summary,
    position_size,
    rank_risks,
    scenario_table,
)
from researchkit.__main__ import main
from researchkit.claims import to_markdown as claims_md


# --- claims -----------------------------------------------------------------

def test_document_grade_is_weakest_load_bearing_claim():
    claims = [
        Claim("매출 +25%", Grade.A),
        Claim("시장점유율 1위", "C"),
        Claim("CEO 인터뷰 일화", Grade.D, load_bearing=False),
    ]
    assert grade_document(claims) == Grade.C


def test_no_load_bearing_claims_means_f():
    assert grade_document([Claim("보조 주장", Grade.A, load_bearing=False)]) == Grade.F
    assert grade_document([]) == Grade.F


def test_grade_from_evidence_prefers_lower_when_incomplete():
    assert Grade.from_evidence(primary_data=True, reproducible_method=True,
                               counter_evidence_checked=True) == Grade.A
    assert Grade.from_evidence(primary_data=True, reproducible_method=True) == Grade.B
    assert Grade.from_evidence(primary_data=False, verifiable_secondary=True) == Grade.C
    assert Grade.from_evidence(primary_data=False, anecdote_or_authority=True) == Grade.D
    assert Grade.from_evidence(primary_data=False) == Grade.F


def test_claims_markdown_contains_table_and_overall():
    md = claims_md([Claim("x", Grade.B, source="10-K p.3")])
    assert "| x | 10-K p.3 | B |" in md
    assert "문서 전체 등급: B" in md


# --- scenarios --------------------------------------------------------------

def test_scenario_table_matches_hand_calculation():
    # Alphabet 예시 리포트의 기본 시나리오: 11.1 × 1.12^3 × 22 ≈ 343
    t = scenario_table(278.99, 11.1, 3, [
        Scenario("강세", 0.18, 28),
        Scenario("기본", 0.12, 22),
        Scenario("약세", 0.03, 16),
    ])
    base = t["rows"][1]
    assert base["target_price"] == pytest.approx(11.1 * 1.12**3 * 22, rel=1e-4)
    assert t["rows"][2]["change"] < 0 < t["rows"][0]["change"]
    assert "weighted_target" not in t


def test_weighted_target_requires_probabilities_summing_to_one():
    cases = [Scenario("강세", 0.2, 25, 0.25), Scenario("기본", 0.1, 20, 0.5),
             Scenario("약세", 0.0, 15, 0.25)]
    t = scenario_table(100, 5, 2, cases)
    expected = sum(r["target_price"] * r["probability"] for r in t["rows"])
    assert t["weighted_target"] == pytest.approx(expected, abs=0.01)

    with pytest.raises(ValueError):
        scenario_table(100, 5, 2, [Scenario("a", 0.1, 20, 0.5), Scenario("b", 0.1, 20, 0.6)])


def test_single_scenario_is_rejected():
    with pytest.raises(ValueError):
        scenario_table(100, 5, 2, [Scenario("기본", 0.1, 20)])


def test_implied_upside():
    assert implied_upside(100, 122) == pytest.approx(0.22)
    with pytest.raises(ValueError):
        implied_upside(0, 10)


# --- sizing -----------------------------------------------------------------

def test_position_size_caps_loss_at_budget():
    # examples/2026-12-quantum-security-event-pulse.md 의 예시와 같은 값
    r = position_size(equity=70_000, risk_fraction=0.005, entry=2.30, stop=1.95)
    assert r["shares"] == 1000
    assert r["max_loss"] == pytest.approx(350.0)
    assert r["max_loss"] <= 70_000 * 0.005


def test_position_size_respects_max_position_cap():
    r = position_size(10_000, 0.01, entry=100, stop=99, max_position_fraction=0.2)
    assert r["shares"] == 20
    assert r["capped_by_max_position"] is True


@pytest.mark.parametrize("kwargs", [
    dict(equity=0, risk_fraction=0.01, entry=10, stop=9),
    dict(equity=1000, risk_fraction=0, entry=10, stop=9),
    dict(equity=1000, risk_fraction=0.01, entry=10, stop=10),
    dict(equity=1000, risk_fraction=0.01, entry=10, stop=11),
])
def test_position_size_rejects_bad_input(kwargs):
    with pytest.raises(ValueError):
        position_size(**kwargs)


# --- risk -------------------------------------------------------------------

def test_rank_risks_orders_by_score_then_impact():
    ranked = rank_risks([
        Risk("희석", 4, 3, "6-K 주식수"),
        Risk("규제", 2, 5),
        Risk("경쟁", 3, 4, "점유율"),
    ])
    # 희석·경쟁 모두 12점 → 영향도가 큰 경쟁이 먼저
    assert [r["name"] for r in ranked] == ["경쟁", "희석", "규제"]
    assert "warning" not in ranked[0]


def test_top_risk_without_monitor_is_flagged():
    ranked = rank_risks([Risk("대만", 2, 5), Risk("금리", 1, 2, "10년물")])
    assert ranked[0]["warning"]


def test_risk_bounds():
    with pytest.raises(ValueError):
        Risk("x", 0, 3)


# --- moat -------------------------------------------------------------------

def test_moat_summary_ignores_unrated():
    s = moat_summary([
        MoatScore("브랜드", 8, "검색 브랜드 인지도"),
        MoatScore("네트워크 효과", 9, "양면 광고 시장"),
        MoatScore("특허·기술", None, ""),
    ])
    assert s["average"] == 8.5
    assert s["label"] == "넓음"
    assert s["strongest"] == "네트워크 효과"
    assert s["unrated"] == 1


def test_moat_score_requires_rationale():
    with pytest.raises(ValueError):
        MoatScore("브랜드", 7, "  ")
    with pytest.raises(ValueError):
        MoatScore("없는원천", 5, "x")


# --- CLI --------------------------------------------------------------------

def test_cli_scenario(capsys):
    code = main(["scenario", "--price", "100", "--eps", "5", "--years", "3",
                 "--case", "강세:0.2:25", "--case", "기본:0.1:20", "--case", "약세:0:15"])
    assert code == 0
    out = capsys.readouterr().out
    assert "| 기본 |" in out and "투자 추천이 아닙니다" in out


def test_cli_size_error_returns_2(capsys):
    code = main(["size", "--equity", "1000", "--risk", "0.01", "--entry", "10", "--stop", "12"])
    assert code == 2
    assert "오류" in capsys.readouterr().err
