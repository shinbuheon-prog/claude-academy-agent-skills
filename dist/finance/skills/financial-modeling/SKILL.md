---
name: financial-modeling
description: "재무·예산·예측 모델을 만들거나 고쳐 시나리오별 결과를 비교한다. 예: 실적 발표 후 재무 모델 업데이트, 재무 모델 구축, 예측과 시나리오 모델링."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 모델링·시나리오 (`financial-modeling`)

재무·예산·예측 모델을 만들거나 고쳐 시나리오별 결과를 비교한다.

유스케이스 **3건**의 주 스킬. 부서 분포: 운용 3.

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

## 참조 양식

작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.

- [`references/earnings-update-checklist.md`](references/earnings-update-checklist.md)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [실적 발표 후 재무 모델 업데이트](../../playbooks/investment-agent/update-your-financial-model-after-earnings.md) | `investment-agent` | Cowork | 1단계 PoC |
| [재무 모델 구축](../../playbooks/investment-agent/build-financial-models.md) | `investment-agent` | Claude 채팅 | 2단계 확대 |
| [예측과 시나리오 모델링](../../playbooks/investment-agent/forecast-scenarios.md) | `investment-agent` | Cowork | 2단계 확대 |
