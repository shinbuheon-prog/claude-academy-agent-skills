---
id: source-insights-from-your-tools-to-build-a-deck
title: "도구에서 인사이트를 모아 덱 만들기"
owner_agent: research-agent
surface: cowork
phase: 2
primary_skill: deck-and-report
secondary_skills: ["synthesis-themes"]
quality_gates: ["source-verifier", "editor", "visualizer"]
connectors: ["업무 커넥터(MCP)"]
tags: ["presentations", "cowork", "connectors", "research-synthesis"]
estimated_minutes: 17
level: 중급
source: https://academy.claude.com/ja/use-cases/source-insights-from-your-tools-to-build-a-deck
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 도구에서 인사이트를 모아 덱 만들기

> 흩어진 출처를 가로질러 단서를 찾고 일관된 줄거리로 발표 자료를 만든다.

**이 조직에서의 용도:** 하우스뷰·운용 전략 회의 자료

| 항목 | 값 |
|---|---|
| 도입 단계 | 2단계 확대 |
| 담당 에이전트 | [`research-agent`](../../agents/research-agent.md) — 리서치 |
| 실행 환경 | Cowork |
| 주 스킬 | [`deck-and-report`](../../skills/deck-and-report/SKILL.md) — 발표 자료·정기 리포트 |
| 보조 스킬 | [`synthesis-themes`](../../skills/synthesis-themes/SKILL.md) |
| 필요 연결 | 업무 커넥터(MCP) |
| 예상 소요 | 17분 · 중급 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/source-insights-from-your-tools-to-build-a-deck) |

## 실행 흐름

주 스킬 `deck-and-report`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 핵심 메시지 3개를 먼저 정한다
2. 메시지당 근거 차트 1개로 스토리라인을 짠다
3. 숫자는 원천과 대조한다
4. 레이아웃·가독성 검수 후 내보낸다

## 입력

- 분석 결과·지표
- 청중과 발표 상황
- 브랜드 템플릿

## 산출물

- 슬라이드(Slides/PPTX) 또는 리포트 + 발표 노트

## 품질 게이트

- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.
- [`editor`](../../agents/quality/editor.md) — 레이아웃과 논리 구성, 길이, 용어를 독자 기준으로 정리한다.
- [`visualizer`](../../agents/quality/visualizer.md) — 핵심 메시지를 고객이 한눈에 이해하는 도식·차트로 바꾼다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
