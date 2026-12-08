---
id: chart-a-metric-from-your-data-warehouse
title: "데이터 웨어하우스 지표 차트화"
owner_agent: research-agent
surface: tag
primary_skill: triage-respond
secondary_skills: ["data-analysis"]
quality_gates: []
connectors: ["데이터 웨어하우스(SQL)"]
tags: ["claude-tag", "data-warehouse", "metrics"]
estimated_minutes: 10
level: 입문
source: https://academy.claude.com/ja/use-cases/chart-a-metric-from-your-data-warehouse
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 데이터 웨어하우스 지표 차트화

> 스레드에서 질문하면 Claude Tag가 쿼리를 돌려 차트와 쿼리로 답한다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`research-agent`](../../agents/research-agent.md) — 리서치·데이터 |
| 실행 환경 | Claude Tag |
| 주 스킬 | [`triage-respond`](../../skills/triage-respond/SKILL.md) — 채널 분류·응답 |
| 보조 스킬 | [`data-analysis`](../../skills/data-analysis/SKILL.md) |
| 필요 연결 | 데이터 웨어하우스(SQL) |
| 예상 소요 | 10분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/chart-a-metric-from-your-data-warehouse) |

## 실행 흐름

주 스킬 `triage-respond`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 메시지를 의도·긴급도로 분류한다
2. 지식 원천으로 답할 수 있으면 답한다
3. 작업(티켓·PR·회의록)으로 바꿀 것은 생성한다
4. 기준 초과(P1 등)만 담당자를 호출한다

## 입력

- 감시 채널·알림 원천
- 분류 기준(우선순위, 담당)
- 참조 지식(런북, 위키, CRM)

## 산출물

- 채널 답변 + 티켓/PR/회의록 + 에스컬레이션

## 품질 게이트

- 없음 — 결과가 바로 채널·DM에 게시되므로, 게시 전 사용자 확인 규칙을 에이전트 설정에 둔다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
