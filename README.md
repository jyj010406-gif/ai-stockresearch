# ai-stockresearch

**판단 재료를 만드는 주식 리서치 프레임워크.** 매수·매도 신호를 내지 않습니다.
Claude Code 에이전트, 리포트 템플릿, 재현 가능한 계산 도구(`researchkit`)로 구성됩니다.

*An open, Korean-first equity research framework for Claude Code: agents, report templates and a zero-dependency Python toolkit for claim grading, scenarios, risk ranking, moat scorecards and loss-budget sizing. It produces decision-support material, never buy/sell calls.*

---

## 왜 만들었나

AI에게 "이 주식 사도 돼?"라고 물으면 그럴듯한 확신을 돌려줍니다. 그 확신이 어디서 왔는지, 어떤 근거가 가장 약한지, 무엇이 일어나면 틀린 것인지는 보통 빠져 있습니다.

이 저장소는 그 반대 방향으로 설계했습니다.

| 원칙 | 구현 |
|---|---|
| 결론보다 근거 | 모든 주장을 A~F로 채점하고, 문서 등급은 **가장 약한 결론 기둥**으로 정함 |
| 한쪽 시나리오 금지 | 시나리오 도구는 2개 미만이면 실행을 거부 |
| 틀리는 조건을 먼저 | 모든 템플릿에 반증 조건(Kill Conditions)과 점검 시점이 필수 |
| 모르면 모른다 | 확인 못 한 수치는 (미검증), 출처 간 불일치는 둘 다 기록 |
| 추천 금지 | CI가 템플릿에서 투자의견·목표주가 칸을 검사해 차단 |

## 구성

```
.claude/agents/      의장 1 + 분석가 5 (기업·재무·산업·모멘텀·리스크)
docs/                원칙, 워크플로, Claim Grading, 페르소나 위원회, 출력 계약, 데이터 출처
templates/           리포트 템플릿 10종
examples/            실제 작성 예시 (Alphabet thesis 점검, 양자보안주 이벤트 점검)
researchkit/         계산 도구 (표준 라이브러리만 사용)
scripts/             템플릿 가드
tests/               pytest
```

## 빠른 시작

### 1. Claude Code에서 리서치

```bash
git clone https://github.com/jyj010406-gif/ai-stockresearch
cd ai-stockresearch
claude --agent equity-research-lead
```

요청 예시:
```
엔비디아 커버리지 개시 — Task 0(이해관계자 질문)부터
테슬라 3분기 실적 리뷰
내 팔란티어 thesis 점검, 반증 조건 포함
이 증권사 리포트 PDF Claim Grading
SEALSQ 왜 급등했는지 이벤트 점검
```

### 2. 계산 도구

```bash
pip install -e .

# 강세·기본·약세 시나리오 (3년, EPS × (1+g)^n × PER)
python -m researchkit scenario --price 278.99 --eps 11.1 --years 3 \
  --case 강세:0.18:28 --case 기본:0.12:22 --case 약세:0.03:16

# 손실 예산 기반 수량 (총자산과 가격은 같은 통화)
python -m researchkit size --equity 70000 --risk 0.005 --entry 2.30 --stop 1.95
```

```python
from researchkit import Claim, Grade, grade_document, Risk, rank_risks

grade_document([
    Claim("FY 매출 가이던스 $27–36M", Grade.A, source="6-K 2026-10-15"),
    Claim("AI가 암호를 곧 깬다", Grade.D, source="SNS 해석"),
])  # -> Grade.D : 결론이 가장 약한 기둥에 기대고 있음

rank_risks([Risk("희석", 5, 4, "6-K·424B"), Risk("내러티브 정정", 4, 4, "반박 기사")])
```

## 워크플로와 템플릿

| 요청 | 템플릿 |
|---|---|
| 커버리지 개시 (5단계) | [coverage-initiation](templates/coverage-initiation.md) |
| 실적 리뷰 | [earnings-review](templates/earnings-review.md) |
| 비교기업 (comps) | [comps](templates/comps.md) |
| DCF | [dcf](templates/dcf.md) |
| thesis 점검 | [thesis-check](templates/thesis-check.md) |
| 아이디어 스크리닝 | [idea-screen](templates/idea-screen.md) |
| 모닝 노트 | [morning-note](templates/morning-note.md) |
| 섹터 개요 | [sector-overview](templates/sector-overview.md) |
| 문서 주장 채점 | [claim-grading](templates/claim-grading.md) |
| 급등·급락 이벤트 점검 | [event-pulse](templates/event-pulse.md) |

모든 템플릿은 같은 출력 계약을 따릅니다: **핵심 요약 3줄 → 본문 → 리스크 → 반증 조건 → 추가 질문 3개 → 미해결 질문 → Self-Destruct Audit.**

## 예시

- [Alphabet thesis 점검 (2026-11)](examples/2026-11-alphabet-thesis-check.md): FCF 마이너스 전환 이후 투자 논리 판정과 반증 조건
- [양자보안주 이벤트 점검 (2026-12)](examples/2026-12-quantum-security-event-pulse.md): 내러티브 급등을 기업 체력과 분리해 보는 법

## 로드맵

- [ ] DART·SEC XBRL에서 재무 추세를 가져와 템플릿 표를 채우는 수집기
- [ ] 해자 정량 게이트 (10년 매출총이익률·ROIC·FCF 지속성)
- [ ] 리츠 NAV·캡레이트, 구조화금융 트랜치 템플릿
- [ ] 한국 증권사 Open API 읽기 전용 시세 어댑터 (주문 엔드포인트 차단)
- [ ] PyPI 배포

## 기여

[CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. 템플릿, 계산 도구, 예시 리포트, 번역 모두 환영합니다.

## 라이선스

MIT

---
*이 저장소의 모든 자료는 투자자문이 아니며, 최종 판단과 책임은 사용자에게 있습니다.*
*Nothing here is investment advice.*
