# 기여 안내 / Contributing

환영합니다. 한국어·영어 모두 괜찮습니다. (Korean or English are both welcome.)

## 기여할 수 있는 것
- **템플릿**: 새 워크플로(예: 리츠 NAV, 구조화금융 트랜치 분석) 템플릿
- **계산 도구**: `researchkit`에 재현 가능한 계산 추가 (외부 의존성 없이)
- **예시 리포트**: `examples/`에 출처가 명확한 리포트
- **문서**: 오탈자, 번역, 설명 보강

## 규칙
1. `docs/principles.md`를 지킵니다. 매수·매도 단정이나 자체 목표주가가 들어간 기여는 받지 않습니다.
2. 새 계산에는 테스트를 붙입니다. 손으로 검산할 수 있는 예시를 하나 이상 넣어 주세요.
3. 새 템플릿은 `scripts/check_templates.py`를 통과해야 합니다.
4. 예시 리포트의 모든 수치에는 출처와 기준일이 있어야 합니다.
5. 키·토큰·개인 계좌 정보는 절대 커밋하지 않습니다.

## 로컬 확인
```bash
pip install -e ".[dev]"
pytest -q
python scripts/check_templates.py
```
