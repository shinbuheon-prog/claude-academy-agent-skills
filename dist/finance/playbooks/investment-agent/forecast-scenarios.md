---
id: forecast-scenarios
title: "예측과 시나리오 모델링"
owner_agent: investment-agent
surface: cowork
phase: 2
primary_skill: financial-modeling
secondary_skills: []
quality_gates: ["red-team-reviewer", "source-verifier"]
connectors: ["스프레드시트"]
tags: ["forecasting", "scenario-planning", "fp-and-a", "spreadsheets"]
estimated_minutes: 11
level: 입문
source: https://academy.claude.com/ja/use-cases/forecast-scenarios
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 예측과 시나리오 모델링

> 전제 메모가 붙은 3가지 시나리오.

**이 조직에서의 용도:** 금리·환율·경기 시나리오별 포트폴리오 영향

| 항목 | 값 |
|---|---|
| 도입 단계 | 2단계 확대 |
| 담당 에이전트 | [`investment-agent`](../../agents/investment-agent.md) — 운용 |
| 실행 환경 | Cowork |
| 주 스킬 | [`financial-modeling`](../../skills/financial-modeling/SKILL.md) — 모델링·시나리오 |
| 필요 연결 | 스프레드시트 |
| 예상 소요 | 11분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/forecast-scenarios) |

## 실행 흐름

주 스킬 `financial-modeling`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 가정과 계산을 분리한 구조로 만든다
2. 시나리오(기본·낙관·비관)를 같은 틀로 돌린다
3. 민감도 높은 가정을 표시한다
4. 결과를 경영진용 요약으로 옮긴다

## 참조 양식

- [`earnings-update-checklist.md`](../../skills/financial-modeling/references/earnings-update-checklist.md)

## 입력

- 기존 모델 또는 원천 재무 데이터
- 가정(성장률·비용·금리)
- 시나리오 정의

## 산출물

- 모델 파일(Excel/Sheet) + 시나리오 비교 + 가정 문서

## 품질 게이트

- [`red-team-reviewer`](../../agents/quality/red-team-reviewer.md) — 결론·가정·논리의 약점을 반대 입장에서 공격하고 반례를 제시한다.
- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
