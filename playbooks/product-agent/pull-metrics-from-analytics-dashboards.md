---
id: pull-metrics-from-analytics-dashboards
title: "분석 대시보드에서 지표 가져오기"
owner_agent: product-agent
surface: chrome
primary_skill: browser-operations
secondary_skills: ["deck-and-report", "data-analysis"]
quality_gates: []
connectors: ["Claude in Chrome"]
tags: ["analytics", "browser-use", "reporting"]
estimated_minutes: 12
level: 입문
source: https://academy.claude.com/ja/use-cases/pull-metrics-from-analytics-dashboards
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 분석 대시보드에서 지표 가져오기

> 대시보드를 직접 조작해 필요한 숫자를 뽑아 요약한다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`product-agent`](../../agents/product-agent.md) — 제품 |
| 실행 환경 | Claude in Chrome |
| 주 스킬 | [`browser-operations`](../../skills/browser-operations/SKILL.md) — 브라우저·파일 조작 |
| 보조 스킬 | [`deck-and-report`](../../skills/deck-and-report/SKILL.md), [`data-analysis`](../../skills/data-analysis/SKILL.md) |
| 필요 연결 | Claude in Chrome |
| 예상 소요 | 12분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/pull-metrics-from-analytics-dashboards) |

## 실행 흐름

주 스킬 `browser-operations`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 작업 대상을 목록화하고 사전 확인을 받는다
2. 되돌릴 수 있는 동작부터 처리한다
3. 제출·삭제·결제 등은 사용자 승인 후 실행한다
4. 처리 로그를 남긴다

## 입력

- 대상 사이트·폴더
- 작업 규칙(분류 기준, 입력 값)
- 승인이 필요한 단계

## 산출물

- 처리 결과 로그 + 정리된 파일/레코드

## 품질 게이트

- 없음 — 결과가 바로 채널·DM에 게시되므로, 게시 전 사용자 확인 규칙을 에이전트 설정에 둔다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
