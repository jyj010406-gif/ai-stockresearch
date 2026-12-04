"""researchkit: 판단 재료를 만드는 리서치 계산 도구.

매수·매도 신호를 내지 않는다. 시나리오, 근거 등급, 리스크 순위, 손실 예산처럼
사람이 판단할 때 쓰는 숫자를 재현 가능하게 계산한다.
"""

from .claims import Claim, Grade, grade_document
from .scenarios import Scenario, scenario_table, implied_upside
from .sizing import position_size
from .risk import Risk, rank_risks
from .moat import MoatScore, moat_summary

__all__ = [
    "Claim",
    "Grade",
    "grade_document",
    "Scenario",
    "scenario_table",
    "implied_upside",
    "position_size",
    "Risk",
    "rank_risks",
    "MoatScore",
    "moat_summary",
]

__version__ = "0.1.0"
