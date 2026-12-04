# CLAUDE.md

이 저장소는 판단 재료를 만드는 주식 리서치 프레임워크입니다.

## 반드시 지킬 것
- 작업 전에 `docs/principles.md`를 읽고 따릅니다. 매수·매도·보유 단정, 자체 목표주가, 포지션 권고를 쓰지 않습니다.
- 리포트는 `templates/`의 해당 템플릿과 `docs/output-contract.md` 순서를 따릅니다.
- 계산(시나리오, 리스크 순위, 해자, 손실 예산)은 `python -m researchkit` 또는 `researchkit` 모듈로 재현 가능하게 합니다.
- 출처 없는 숫자를 만들지 않습니다. 확인 못 한 값은 (미검증)으로 표시합니다.
- 시세 사이트의 자동 접근 차단을 우회하지 않습니다.
- 키·토큰·개인 계좌 정보는 커밋하지 않습니다.

## 에이전트
`.claude/agents/`의 `equity-research-lead`가 의장입니다. 다섯 분석가를 병렬로 돌리고 risk-analyst를 마지막에 실행합니다.

## 개발
```bash
pip install -e ".[dev]"
pytest -q
python scripts/check_templates.py
```
