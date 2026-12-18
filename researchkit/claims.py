"""Claim Grading: 문서 속 주장을 A~F로 채점한다.

규칙
- A: 1차 데이터 + 재현 가능한 방법론 + 반대 증거 검토
- B: 1차 데이터 기반이나 방법론 일부 불투명
- C: 2차 출처, 검증 가능하나 미검증
- D: 권위 호소·일화뿐
- F: 근거 없이 확신 어투만

문서 전체 등급은 결론을 떠받치는 주장(load_bearing=True) 중 가장 낮은 등급이다.
가장 약한 기둥이 무너지면 결론도 무너지기 때문이다.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable


class Grade(str, Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    @property
    def rank(self) -> int:
        """숫자가 클수록 약한 근거."""
        return "ABCDF".index(self.value)

    @classmethod
    def from_evidence(
        cls,
        *,
        primary_data: bool,
        reproducible_method: bool = False,
        counter_evidence_checked: bool = False,
        verifiable_secondary: bool = False,
        anecdote_or_authority: bool = False,
    ) -> "Grade":
        """증거 특성으로 등급을 정한다. 판단이 애매하면 낮은 쪽을 고른다."""
        if primary_data and reproducible_method and counter_evidence_checked:
            return cls.A
        if primary_data:
            return cls.B
        if verifiable_secondary:
            return cls.C
        if anecdote_or_authority:
            return cls.D
        return cls.F


DESCRIPTIONS = {
    Grade.A: "1차 데이터 + 재현 가능한 방법론 + 반대 증거 검토",
    Grade.B: "1차 데이터 기반, 방법론 일부 불투명",
    Grade.C: "2차 출처, 검증 가능하나 미검증",
    Grade.D: "권위 호소·일화뿐",
    Grade.F: "근거 없이 확신 어투만",
}


@dataclass
class Claim:
    text: str
    grade: Grade
    source: str = ""
    load_bearing: bool = True
    fallacies: list[str] = field(default_factory=list)
    counter_evidence: str = ""

    def __post_init__(self) -> None:
        if isinstance(self.grade, str):
            self.grade = Grade(self.grade.upper())


def grade_document(claims: Iterable[Claim]) -> Grade:
    """결론을 떠받치는 주장 중 최저 등급을 문서 등급으로 돌려준다.

    load_bearing 주장이 하나도 없으면 결론에 근거가 없다는 뜻이므로 F.
    """
    pillars = [c for c in claims if c.load_bearing]
    if not pillars:
        return Grade.F
    return max((c.grade for c in pillars), key=lambda g: g.rank)


def to_markdown(claims: Iterable[Claim]) -> str:
    """프로젝트 표준 표 형식으로 출력한다."""
    claims = list(claims)
    rows = [
        "| 주장 | 원문 근거 | 등급 | 논리 오류 | 반증 증거 | 판정 |",
        "|---|---|---|---|---|---|",
    ]
    for c in claims:
        verdict = "결론 기둥" if c.load_bearing else "보조"
        rows.append(
            f"| {c.text} | {c.source or '-'} | {c.grade.value} | "
            f"{', '.join(c.fallacies) or '-'} | {c.counter_evidence or '-'} | {verdict} |"
        )
    rows.append("")
    rows.append(f"**문서 전체 등급: {grade_document(claims).value}** (결론 기둥 중 최저 등급)")
    return "\n".join(rows)
