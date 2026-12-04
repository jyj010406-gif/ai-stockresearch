"""명령줄 진입점.

예:
  python -m researchkit scenario --price 278.99 --eps 11.1 --years 3 \
      --case 강세:0.18:28 --case 기본:0.12:22 --case 약세:0.03:16
  python -m researchkit size --equity 100000000 --risk 0.005 --entry 2.30 --stop 1.95
"""

from __future__ import annotations

import argparse
import json
import sys

from . import scenarios, sizing


def _parse_case(text: str) -> scenarios.Scenario:
    parts = text.split(":")
    if len(parts) not in (3, 4):
        raise argparse.ArgumentTypeError("형식: 이름:성장률:PER[:확률]  예) 기본:0.12:22")
    name, g, pe = parts[0], float(parts[1]), float(parts[2])
    prob = float(parts[3]) if len(parts) == 4 else None
    return scenarios.Scenario(name, g, pe, prob)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="researchkit", description="판단 재료 계산 도구")
    sub = p.add_subparsers(dest="cmd", required=True)

    sc = sub.add_parser("scenario", help="강세·기본·약세 시나리오")
    sc.add_argument("--price", type=float, required=True)
    sc.add_argument("--eps", type=float, required=True)
    sc.add_argument("--years", type=int, default=3)
    sc.add_argument("--case", type=_parse_case, action="append", required=True)
    sc.add_argument("--json", action="store_true")

    sz = sub.add_parser("size", help="손실 예산 기반 수량")
    sz.add_argument("--equity", type=float, required=True)
    sz.add_argument("--risk", type=float, required=True, help="0.005 = 0.5%%")
    sz.add_argument("--entry", type=float, required=True)
    sz.add_argument("--stop", type=float, required=True)
    sz.add_argument("--max-position", type=float, default=None)

    a = p.parse_args(argv)
    try:
        if a.cmd == "scenario":
            t = scenarios.scenario_table(a.price, a.eps, a.years, a.case)
            print(json.dumps(t, ensure_ascii=False, indent=2) if a.json else scenarios.to_markdown(t))
        else:
            r = sizing.position_size(a.equity, a.risk, a.entry, a.stop, a.max_position)
            print(json.dumps(r, ensure_ascii=False, indent=2))
    except ValueError as e:
        print(f"오류: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
