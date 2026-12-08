---
id: workflow-improvement-planner
title: "워크플로 개선 플래너"
owner_agent: production-quality-agent
surface: chat
phase: 2
primary_skill: interactive-artifact
secondary_skills: []
quality_gates: ["visualizer"]
connectors: []
tags: ["process-improvement", "planning-template", "artifacts"]
estimated_minutes: 16
level: 입문
source: https://academy.claude.com/ja/use-cases/workflow-improvement-planner
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 워크플로 개선 플래너

> 업무 과제를 정의하고 AI 활용 해결책이 담긴 개선 계획으로 바꾼다.

**이 조직에서의 용도:** 현장 개선 과제 기획

| 항목 | 값 |
|---|---|
| 도입 단계 | 2단계 확대 |
| 담당 에이전트 | [`production-quality-agent`](../../agents/production-quality-agent.md) — 생산·품질 |
| 실행 환경 | Claude 채팅 |
| 주 스킬 | [`interactive-artifact`](../../skills/interactive-artifact/SKILL.md) — 인터랙티브 아티팩트 |
| 필요 연결 | 없음(대화·업로드 파일만) |
| 예상 소요 | 16분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/workflow-improvement-planner) |

## 실행 흐름

주 스킬 `interactive-artifact`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 조작 변수와 보여줄 결과를 정한다
2. 작은 동작 버전을 먼저 만든다
3. 사용자 피드백으로 반복 개선한다
4. 공유 가능한 아티팩트로 게시한다

## 입력

- 개념이나 데이터
- 사용자가 조작할 변수
- 사용 맥락(수업, 개인, 설득)

## 산출물

- 인터랙티브 아티팩트(HTML/앱)

## 품질 게이트

- [`visualizer`](../../agents/quality/visualizer.md) — 핵심 메시지를 고객이 한눈에 이해하는 도식·차트로 바꾼다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
