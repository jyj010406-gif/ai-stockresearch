"""강세·기본·약세 시나리오 계산.

목표가 = 현재 EPS × (1 + 연성장률)^년수 × 목표 PER
한쪽 시나리오만 제시하지 않도록 항상 세 개를 함께 계산한다.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    name: str
    eps_growth: float  # 연성장률, 0.12 = 12%
    target_pe: float
    probability: float | None = None  # 선택. 합이 1이면 확률가중 값을 계산

    def target_price(self, eps: float, years: int) -> float:
        if years < 0:
            raise ValueError("years는 0 이상이어야 합니다")
        if self.target_pe <= 0:
            raise ValueError("target_pe는 양수여야 합니다")
        return eps * (1 + self.eps_growth) ** years * self.target_pe


def implied_upside(price: float, target: float) -> float:
    """현재가 대비 변화율. 0.22 = +22%."""
    if price <= 0:
        raise ValueError("price는 양수여야 합니다")
    return target / price - 1


def scenario_table(
    price: float,
    eps: float,
    years: int,
    scenarios: list[Scenario],
) -> dict:
    """시나리오별 목표가·변화율과, 확률이 주어졌다면 확률가중 값을 돌려준다."""
    if len(scenarios) < 2:
        raise ValueError("시나리오는 최소 2개(가능하면 강세·기본·약세 3개)가 필요합니다")

    rows = []
    for s in scenarios:
        tp = s.target_price(eps, years)
        rows.append(
            {
                "name": s.name,
                "eps_growth": s.eps_growth,
                "target_pe": s.target_pe,
                "target_price": round(tp, 2),
                "change": round(implied_upside(price, tp), 4),
                "probability": s.probability,
            }
        )

    result: dict = {"price": price, "eps": eps, "years": years, "rows": rows}

    probs = [s.probability for s in scenarios]
    if all(p is not None for p in probs):
        total = sum(probs)  # type: ignore[arg-type]
        if abs(total - 1) > 1e-6:
            raise ValueError(f"확률 합이 1이 아닙니다: {total}")
        weighted = sum(r["target_price"] * r["probability"] for r in rows)
        result["weighted_target"] = round(weighted, 2)
        result["weighted_change"] = round(implied_upside(price, weighted), 4)
    return result


def to_markdown(table: dict) -> str:
    lines = [
        f"기준: 현재가 {table['price']}, EPS {table['eps']}, {table['years']}년",
        "",
        "| 시나리오 | EPS 연성장 | 목표 PER | 계산 가격 | 현재가 대비 |",
        "|---|---|---|---|---|",
    ]
    for r in table["rows"]:
        lines.append(
            f"| {r['name']} | {r['eps_growth']:.0%} | {r['target_pe']:g}x | "
            f"{r['target_price']:,.2f} | {r['change']:+.0%} |"
        )
    if "weighted_target" in table:
        lines.append("")
        lines.append(
            f"확률가중: {table['weighted_target']:,.2f} ({table['weighted_change']:+.0%})"
        )
    lines.append("")
    lines.append("> 시나리오 계산이며 목표가 제시나 투자 추천이 아닙니다.")
    return "\n".join(lines)
