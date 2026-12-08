---
name: financial-modeling
description: "재무·예산·예측 모델을 만들거나 고쳐 시나리오별 결과를 비교한다. 예: 재무 모델 구축, 예측과 시나리오 모델링, 예산 미래를 나란히 보기, 물려받은 스프레드시트 이해와 확장."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 모델링·시나리오 (`financial-modeling`)

재무·예산·예측 모델을 만들거나 고쳐 시나리오별 결과를 비교한다.

Academy 유스케이스 **7건**의 주 스킬. 부서 분포: 재무 6, 개인 1.

## 입력

- 기존 모델 또는 원천 재무 데이터
- 가정(성장률·비용·금리)
- 시나리오 정의

## 절차

1. 가정과 계산을 분리한 구조로 만든다
2. 시나리오(기본·낙관·비관)를 같은 틀로 돌린다
3. 민감도 높은 가정을 표시한다
4. 결과를 경영진용 요약으로 옮긴다

## 산출물

- 모델 파일(Excel/Sheet) + 시나리오 비교 + 가정 문서

## 품질 게이트

- `red-team-reviewer` (레드팀 리뷰어)
- `source-verifier` (출처 검증자)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [재무 모델 구축](../../playbooks/finance-agent/build-financial-models.md) | `finance-agent` | Claude 채팅 |
| [예측과 시나리오 모델링](../../playbooks/finance-agent/forecast-scenarios.md) | `finance-agent` | Cowork |
| [예산 미래를 나란히 보기](../../playbooks/finance-agent/see-budget-futures-side-by-side.md) | `finance-agent` | Claude 채팅 |
| [물려받은 스프레드시트 이해와 확장](../../playbooks/finance-agent/understand-and-extend-an-inherited-spreadsheet.md) | `finance-agent` | Claude 채팅 |
| [실적 발표 후 재무 모델 업데이트](../../playbooks/finance-agent/update-your-financial-model-after-earnings.md) | `finance-agent` | Cowork |
| [Excel로 준비금 검증과 신고 내러티브](../../playbooks/finance-agent/validate-reserves-and-draft-filing-narrative-with-claude-for-excel.md) | `finance-agent` | Cowork |
| [시나리오별 재무 계획 스트레스 테스트](../../playbooks/personal-agent/stress-test-your-financial-plan-across-scenarios.md) | `personal-agent` | Claude 채팅 |
