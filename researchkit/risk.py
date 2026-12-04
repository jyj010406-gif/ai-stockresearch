"""리스크 순위: 발생확률 × 영향도.

1순위 리스크에는 반드시 모니터링 지표를 하나 붙인다.
지표가 없는 1순위 리스크는 '관리 불가'로 표시한다.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Risk:
    name: str
    probability: int  # 1~5
    impact: int  # 1~5
    monitor: str = ""  # 모니터링 지표

    def __post_init__(self) -> None:
        for label, v in (("probability", self.probability), ("impact", self.impact)):
            if not 1 <= v <= 5:
                raise ValueError(f"{label}는 1~5 사이여야 합니다: {v}")

    @property
    def score(self) -> int:
        return self.probability * self.impact


def rank_risks(risks: list[Risk]) -> list[dict]:
    """점수 내림차순. 동점이면 영향도가 큰 쪽을 위로."""
    ordered = sorted(risks, key=lambda r: (r.score, r.impact), reverse=True)
    out = []
    for i, r in enumerate(ordered, start=1):
        row = {
            "rank": i,
            "name": r.name,
            "probability": r.probability,
            "impact": r.impact,
            "score": r.score,
            "monitor": r.monitor,
        }
        if i == 1 and not r.monitor:
            row["warning"] = "1순위 리스크에 모니터링 지표가 없습니다"
        out.append(row)
    return out
