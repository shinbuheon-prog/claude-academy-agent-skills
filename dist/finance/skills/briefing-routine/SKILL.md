---
name: briefing-routine
description: "캘린더·메일·메시지·트래커를 정해진 시각에 훑어 일일/주간 브리핑을 만든다. 예: 여러 도구를 묶은 일일 브리핑, 다음 주 회의 미리 준비."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 정기 브리핑·루틴 (`briefing-routine`)

캘린더·메일·메시지·트래커를 정해진 시각에 훑어 일일/주간 브리핑을 만든다.

유스케이스 **2건**의 주 스킬. 부서 분포: 공통 업무 2.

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

## 참조 양식

작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.

- [`references/morning-brief-format.md`](references/morning-brief-format.md)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [여러 도구를 묶은 일일 브리핑](../../playbooks/workplace-agent/build-a-daily-briefing-across-your-tools.md) | `workplace-agent` | Cowork | 1단계 PoC |
| [다음 주 회의 미리 준비](../../playbooks/workplace-agent/week-ahead-prep.md) | `workplace-agent` | Cowork | 2단계 확대 |
