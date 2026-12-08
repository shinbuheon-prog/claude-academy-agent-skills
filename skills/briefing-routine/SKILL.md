---
name: briefing-routine
description: "캘린더·메일·메시지·트래커를 정해진 시각에 훑어 일일/주간 브리핑을 만든다. 예: DM으로 받는 회의 준비와 주간 정리, 채널과 트래커로 주간 현황 게시, 여러 도구를 묶은 일일 브리핑, Slack·Teams 메시지 일괄 확인."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 정기 브리핑·루틴 (`briefing-routine`)

캘린더·메일·메시지·트래커를 정해진 시각에 훑어 일일/주간 브리핑을 만든다.

Academy 유스케이스 **8건**의 주 스킬. 부서 분포: 공통 업무 6, 운영 2.

## 입력

- 연결 도구(캘린더, 메일, Slack, 트래커)
- 주기와 시각
- 수신 채널

## 절차

1. 예약 작업(스케줄)으로 트리거한다
2. 도구별로 '새로 생긴 것·마감 임박·결정 필요'만 추린다
3. 회의별 준비 메모를 붙인다
4. 정해진 형식으로 DM/문서에 게시한다

## 산출물

- 브리핑 메시지/문서(정기)

## 품질 게이트

- 별도 게이트 없음. 외부 게시·변경 동작은 사용자 승인 후 실행

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [DM으로 받는 회의 준비와 주간 정리](../../playbooks/operations-agent/meeting-prep-and-a-weekly-recap-in-your-dm-with-claude.md) | `operations-agent` | Claude Tag |
| [채널과 트래커로 주간 현황 게시](../../playbooks/operations-agent/weekly-status-posts-from-the-teams-channels-and-tracker.md) | `operations-agent` | Claude Tag |
| [여러 도구를 묶은 일일 브리핑](../../playbooks/workplace-agent/build-a-daily-briefing-across-your-tools.md) | `workplace-agent` | Cowork |
| [Slack·Teams 메시지 일괄 확인](../../playbooks/workplace-agent/message-sweep.md) | `workplace-agent` | Cowork |
| [아침·저녁 북엔드](../../playbooks/workplace-agent/morning-evening.md) | `workplace-agent` | Cowork |
| [캘린더로 준비와 계획](../../playbooks/workplace-agent/prepare-and-plan-from-your-calendar.md) | `workplace-agent` | Claude in Chrome |
| [한 주 준비 빠르게](../../playbooks/workplace-agent/quickly-prep-for-your-week.md) | `workplace-agent` | Claude 채팅 |
| [다음 주 회의 미리 준비](../../playbooks/workplace-agent/week-ahead-prep.md) | `workplace-agent` | Cowork |
