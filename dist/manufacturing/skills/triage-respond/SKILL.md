---
name: triage-respond
description: "Slack 채널이나 알림을 감시하며 요청을 분류·답변하고 필요할 때만 사람을 호출한다. 예: IT 헬프 채널 요청 응답, 통화 녹취로 회의록과 할 일 만들기."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 채널 분류·응답 (`triage-respond`)

Slack 채널이나 알림을 감시하며 요청을 분류·답변하고 필요할 때만 사람을 호출한다.

유스케이스 **2건**의 주 스킬. 부서 분포: 운영·IT 2.

## 입력

- 감시 채널·알림 원천
- 분류 기준(우선순위, 담당)
- 참조 지식(런북, 위키, CRM)

## 절차

1. 메시지를 의도·긴급도로 분류한다
2. 지식 원천으로 답할 수 있으면 답한다
3. 작업(티켓·PR·회의록)으로 바꿀 것은 생성한다
4. 기준 초과(P1 등)만 담당자를 호출한다

## 산출물

- 채널 답변 + 티켓/PR/회의록 + 에스컬레이션

## 품질 게이트

- 별도 게이트 없음. 외부 게시·변경 동작은 사용자 승인 후 실행

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [IT 헬프 채널 요청 응답](../../playbooks/operations-agent/answer-requests-in-the-it-help-channel.md) | `operations-agent` | Claude Tag | 2단계 확대 |
| [통화 녹취로 회의록과 할 일 만들기](../../playbooks/operations-agent/meeting-notes-and-filed-tasks-from-a-call-transcript.md) | `operations-agent` | Claude Tag | 2단계 확대 |
