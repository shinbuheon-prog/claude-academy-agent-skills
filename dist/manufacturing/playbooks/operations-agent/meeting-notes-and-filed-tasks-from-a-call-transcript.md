---
id: meeting-notes-and-filed-tasks-from-a-call-transcript
title: "통화 녹취로 회의록과 할 일 만들기"
owner_agent: operations-agent
surface: tag
phase: 2
primary_skill: triage-respond
secondary_skills: []
quality_gates: []
connectors: ["이슈 트래커"]
tags: ["claude-tag", "operations", "meeting-notes", "tickets"]
estimated_minutes: 10
level: 입문
source: https://academy.claude.com/ja/use-cases/meeting-notes-and-filed-tasks-from-a-call-transcript
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 통화 녹취로 회의록과 할 일 만들기

> Claude Tag가 녹취에서 결정·액션을 답글로 달고 티켓과 메모 페이지를 만든다.

**이 조직에서의 용도:** 생산·품질 회의록과 할 일 등록

| 항목 | 값 |
|---|---|
| 도입 단계 | 2단계 확대 |
| 담당 에이전트 | [`operations-agent`](../../agents/operations-agent.md) — 운영·IT |
| 실행 환경 | Claude Tag |
| 주 스킬 | [`triage-respond`](../../skills/triage-respond/SKILL.md) — 채널 분류·응답 |
| 필요 연결 | 이슈 트래커 |
| 예상 소요 | 10분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/meeting-notes-and-filed-tasks-from-a-call-transcript) |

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
