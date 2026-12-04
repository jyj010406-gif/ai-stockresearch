# 워크플로

## 한눈에 보기

| # | 요청 예시 | 워크플로 | 템플릿 | 산출물 |
|---|---|---|---|---|
| 1 | "○○ 커버리지 개시" | Coverage initiation | [coverage-initiation.md](../templates/coverage-initiation.md) | 5단계 → 최종 리포트 |
| 2 | "○○ 실적 리뷰" | Earnings review | [earnings-review.md](../templates/earnings-review.md) | 8~12p 또는 간결한 MD |
| 3 | "○○ comps" | Comparable company analysis | [comps.md](../templates/comps.md) | 멀티플 표 |
| 4 | "○○ DCF" | DCF support | [dcf.md](../templates/dcf.md) | WACC·추정·민감도 |
| 5 | "thesis 점검" | Thesis check | [thesis-check.md](../templates/thesis-check.md) | 페르소나 위원회 판정 |
| 6 | "아이디어 발굴" | Idea screening | [idea-screen.md](../templates/idea-screen.md) | 근거·리스크 포함 후보 |
| 7 | "모닝 노트" | Morning note | [morning-note.md](../templates/morning-note.md) | 고정 스키마 + carry-over |
| 8 | "섹터 개요" | Sector overview | [sector-overview.md](../templates/sector-overview.md) | 섹터 지도·밸류 비교 |
| + | "이 리포트 채점" | Claim grading | [claim-grading.md](../templates/claim-grading.md) | A~F 주장 표 |
| + | "왜 급등/급락?" | Event pulse | [event-pulse.md](../templates/event-pulse.md) | 촉매 타임라인·규칙 기반 시나리오 |

## 커버리지 개시 5단계

한 번에 한 단계씩 진행하고, 단계마다 사용자 확인을 받습니다.

| Task | 이름 | 선행 조건 | 산출물 |
|---|---|---|---|
| 0 | 이해관계자 질문 | 회사 또는 티커 | 4관점 × 질문 2개 |
| 1 | 기업 리서치 | Task 0 | 리서치 문서 |
| 2 | 재무 모델링 | 재무제표/공시 | 모델 (수식 기반) |
| 3 | 밸류에이션 | Task 2 | 시나리오 + 멀티플 맥락 |
| 4 | 차트 | Task 1~3 + 시장 데이터 | 차트 패키지 |
| 5 | 최종 리포트 | Task 1~4 + 페르소나 위원회 | 리포트 |

대형 작업(문서 3개 이상 또는 10쪽 초과)은 **Gather → Act → Verify** 순서로 진행합니다.

## 이해관계자 관점 질문

분석 전에 아래 6개 관점 중 4개를 골라 관점마다 질문 2개를 만듭니다. 답하지 못한 질문은 리포트의 **미해결 질문** 섹션으로 넘깁니다.

장기주주 · 공매도 세력 · 경영진 · 경쟁사 · 규제기관 · 채권자

## 페르소나 위원회

투자 논리의 **강도**를 판정합니다. 매매 추천이 아닙니다. 자세한 내용은 [persona-council.md](persona-council.md).

## 정량 모듈

| 모듈 | 내용 | 도구 |
|---|---|---|
| 해자 스코어카드 | 5개 원천 1~10점(또는 평가 불가) + 근거 1줄 | `researchkit.moat` |
| 리스크 순위 | 확률 × 영향도, 1순위에 모니터링 지표 | `researchkit.risk` |
| 시나리오 | 강세·기본·약세 목표가와 확률가중 값 | `researchkit.scenarios` |
| 밸류에이션 맥락 | PER, PEG, PBR, EV/EBITDA, P/S, FCF Yield, ROIC를 과거·피어 평균과 비교 → 고평가/저평가/중립 | 템플릿 표 |
| 기술적 지표 | RSI, 볼린저밴드, 20/60/120일선 — 보조 맥락으로만 | 템플릿 표 |
| 내러티브 vs 숫자 | 시장 내러티브를 실측 수치에 매핑, 근거 없으면 "미검증 스토리" | 템플릿 표 |
| 손실 예산 | 진입·손절가가 정해진 뒤 수량 계산 | `researchkit.sizing` |

## 출력 계약

모든 리포트는 다음 순서를 따릅니다. 자세한 내용은 [output-contract.md](output-contract.md).

1. 핵심 요약 (정확히 3줄)
2. 본문 분석 (숫자는 표)
3. 리스크 요인
4. 반증 조건 및 점검 시점
5. 추가로 확인하면 좋은 질문 3개
6. 미해결 질문 (없으면 "없음")
7. Self-Destruct Audit (주요 산출물)
