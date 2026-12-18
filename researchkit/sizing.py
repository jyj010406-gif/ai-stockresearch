"""손실 예산 기반 수량 계산.

수량 = (총자산 × 1회 허용 손실 비율) ÷ (진입가 − 손절가)

종목 추천이 아니라, 이미 본인이 정한 진입·손절 가격에서
"틀렸을 때 얼마를 잃는가"를 먼저 고정하는 계산이다.
"""

from __future__ import annotations

import math


def position_size(
    equity: float,
    risk_fraction: float,
    entry: float,
    stop: float,
    max_position_fraction: float | None = None,
) -> dict:
    """
    equity: 총 평가자산 (entry·stop과 같은 통화)
    risk_fraction: 1회 허용 손실 비율 (0.005 = 0.5%)
    entry, stop: 진입가, 손절가 (롱 기준 stop < entry)
    max_position_fraction: 한 종목 최대 비중 상한 (선택)
    """
    if equity <= 0:
        raise ValueError("equity는 양수여야 합니다")
    if not 0 < risk_fraction < 1:
        raise ValueError("risk_fraction은 0과 1 사이여야 합니다")
    if entry <= 0 or stop <= 0:
        raise ValueError("가격은 양수여야 합니다")
    if stop >= entry:
        raise ValueError("롱 포지션은 손절가가 진입가보다 낮아야 합니다")

    risk_budget = equity * risk_fraction
    per_share_risk = entry - stop
    shares = math.floor(risk_budget / per_share_risk)
    capped = False

    if max_position_fraction is not None:
        cap_shares = math.floor(equity * max_position_fraction / entry)
        if shares > cap_shares:
            shares = cap_shares
            capped = True

    notional = shares * entry
    return {
        "shares": shares,
        "notional": round(notional, 2),
        "position_fraction": round(notional / equity, 4),
        "max_loss": round(shares * per_share_risk, 2),
        "stop_distance": round(per_share_risk / entry, 4),
        "capped_by_max_position": capped,
    }
