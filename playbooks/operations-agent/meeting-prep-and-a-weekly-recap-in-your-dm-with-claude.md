---
id: meeting-prep-and-a-weekly-recap-in-your-dm-with-claude
title: "DM으로 받는 회의 준비와 주간 정리"
owner_agent: operations-agent
surface: tag
primary_skill: briefing-routine
secondary_skills: ["research-brief"]
quality_gates: []
connectors: []
tags: ["claude-tag", "exec", "direct-messages", "routines", "meeting-prep"]
estimated_minutes: 10
level: 입문
source: https://academy.claude.com/ja/use-cases/meeting-prep-and-a-weekly-recap-in-your-dm-with-claude
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# DM으로 받는 회의 준비와 주간 정리

> 회의 전 준비 메모와 금요일 전달용 주간 정리를 Claude Tag가 올린다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`operations-agent`](../../agents/operations-agent.md) — 운영 |
| 실행 환경 | Claude Tag |
| 주 스킬 | [`briefing-routine`](../../skills/briefing-routine/SKILL.md) — 정기 브리핑·루틴 |
| 보조 스킬 | [`research-brief`](../../skills/research-brief/SKILL.md) |
| 필요 연결 | 없음(대화·업로드 파일만) |
| 예상 소요 | 10분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/meeting-prep-and-a-weekly-recap-in-your-dm-with-claude) |

## 실행 흐름

주 스킬 `briefing-routine`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 예약 작업(스케줄)으로 트리거한다
2. 도구별로 '새로 생긴 것·마감 임박·결정 필요'만 추린다
3. 회의별 준비 메모를 붙인다
4. 정해진 형식으로 DM/문서에 게시한다

## 입력

- 연결 도구(캘린더, 메일, Slack, 트래커)
- 주기와 시각
- 수신 채널

## 산출물

- 브리핑 메시지/문서(정기)

## 품질 게이트

- 없음 — 결과가 바로 채널·DM에 게시되므로, 게시 전 사용자 확인 규칙을 에이전트 설정에 둔다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
