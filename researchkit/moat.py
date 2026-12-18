"""해자 스코어카드: 5개 원천을 1~10점(또는 평가 불가)으로 채점.

평가 불가(None)는 0점으로 치지 않고 평균에서 뺀다.
근거 없는 점수는 받지 않는다.
"""

from __future__ import annotations

from dataclasses import dataclass

SOURCES = ("브랜드", "네트워크 효과", "전환비용", "비용우위", "특허·기술")


@dataclass
class MoatScore:
    source: str
    score: int | None
    rationale: str

    def __post_init__(self) -> None:
        if self.source not in SOURCES:
            raise ValueError(f"알 수 없는 해자 원천: {self.source} (허용: {SOURCES})")
        if self.score is not None and not 1 <= self.score <= 10:
            raise ValueError("score는 1~10 또는 None(평가 불가)이어야 합니다")
        if self.score is not None and not self.rationale.strip():
            raise ValueError(f"{self.source}: 점수에는 근거 1줄이 필요합니다")


def moat_summary(scores: list[MoatScore]) -> dict:
    rated = [s for s in scores if s.score is not None]
    if not rated:
        return {"average": None, "strongest": None, "rated": 0, "unrated": len(scores)}
    avg = sum(s.score for s in rated) / len(rated)  # type: ignore[misc]
    strongest = max(rated, key=lambda s: s.score)  # type: ignore[arg-type,return-value]
    if avg >= 7:
        label = "넓음"
    elif avg >= 4:
        label = "보통"
    else:
        label = "좁음"
    return {
        "average": round(avg, 2),
        "label": label,
        "strongest": strongest.source,
        "rated": len(rated),
        "unrated": len(scores) - len(rated),
    }
