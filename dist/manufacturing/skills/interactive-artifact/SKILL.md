---
name: interactive-artifact
description: "대화 중에 시뮬레이터·도해·앱·학습 도구 같은 인터랙티브 결과물을 만든다. 예: 프로세스 플로차트 만들기, 워크플로 개선 플래너."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 인터랙티브 아티팩트 (`interactive-artifact`)

대화 중에 시뮬레이터·도해·앱·학습 도구 같은 인터랙티브 결과물을 만든다.

유스케이스 **2건**의 주 스킬. 부서 분포: 생산·품질 2.

## 입력

- 개념이나 데이터
- 사용자가 조작할 변수
- 사용 맥락(수업, 개인, 설득)

## 절차

1. 조작 변수와 보여줄 결과를 정한다
2. 작은 동작 버전을 먼저 만든다
3. 사용자 피드백으로 반복 개선한다
4. 공유 가능한 아티팩트로 게시한다

## 산출물

- 인터랙티브 아티팩트(HTML/앱)

## 품질 게이트

- `visualizer` (시각화 담당)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [프로세스 플로차트 만들기](../../playbooks/production-quality-agent/create-a-process-flowchart.md) | `production-quality-agent` | Claude 채팅 | 1단계 PoC |
| [워크플로 개선 플래너](../../playbooks/production-quality-agent/workflow-improvement-planner.md) | `production-quality-agent` | Claude 채팅 | 2단계 확대 |
