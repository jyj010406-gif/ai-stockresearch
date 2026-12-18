#!/usr/bin/env python3
"""템플릿 가드: 모든 리포트 템플릿이 출력 계약을 지키는지 검사한다.

- 필수 섹션: 핵심 요약, 반증 조건, 미해결 질문
- 필수 고지: "투자자문이 아니며"
- 금지: 단정적 레이팅 칸(목표가·투자의견 Buy/Sell 등)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["핵심 요약", "반증 조건", "미해결 질문", "투자자문이 아니며"]
FORBIDDEN = [
    re.compile(r"투자의견\s*[:：]"),
    re.compile(r"\b(Buy|Sell|Overweight|Underweight)\s*레이팅", re.I),
    re.compile(r"목표주가\s*[:：]"),
    re.compile(r"최종\s*권고"),
]


def main() -> int:
    problems: list[str] = []
    files = sorted((ROOT / "templates").glob("*.md"))
    if not files:
        problems.append("templates/ 에 템플릿이 없습니다")
    for f in files:
        text = f.read_text(encoding="utf-8")
        for req in REQUIRED:
            if req not in text:
                problems.append(f"{f.name}: 필수 문구 누락 '{req}'")
        for pat in FORBIDDEN:
            if pat.search(text):
                problems.append(f"{f.name}: 금지 패턴 '{pat.pattern}'")
    for p in problems:
        print(p)
    print(f"검사한 템플릿 {len(files)}개, 문제 {len(problems)}건")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
