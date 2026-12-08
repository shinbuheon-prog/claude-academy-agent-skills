---
name: interactive-artifact
description: "대화 중에 시뮬레이터·도해·앱·학습 도구 같은 인터랙티브 결과물을 만든다. 예: 실제 컴포넌트로 만든 클릭 프로토타입, 화이트보드 수업 살리기, 커리어 경로 계획, 강의계획서 짜기."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 인터랙티브 아티팩트 (`interactive-artifact`)

대화 중에 시뮬레이터·도해·앱·학습 도구 같은 인터랙티브 결과물을 만든다.

Academy 유스케이스 **21건**의 주 스킬. 부서 분포: 개인 8, 교육 5, 공통 업무 5, 디자인 1, 운영 1, 리서치·데이터 1.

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

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [실제 컴포넌트로 만든 클릭 프로토타입](../../playbooks/design-agent/clickable-prototype.md) | `design-agent` | Cowork |
| [화이트보드 수업 살리기](../../playbooks/education-agent/bring-your-whiteboard-lesson-to-life.md) | `education-agent` | Claude 채팅 |
| [커리어 경로 계획](../../playbooks/education-agent/plan-your-career-path.md) | `education-agent` | Claude 채팅 |
| [강의계획서 짜기](../../playbooks/education-agent/plan-your-syllabus-see-which-weeks-are-locked.md) | `education-agent` | Claude 채팅 |
| [피드백 있는 케이스 면접 연습](../../playbooks/education-agent/practice-case-interviews-with-feedback.md) | `education-agent` | Claude 채팅 |
| [대화 중 원리 시각화](../../playbooks/education-agent/visualize-the-mechanism-behind-an-explanation-mid-chat.md) | `education-agent` | Claude 채팅 |
| [워크플로 개선 플래너](../../playbooks/operations-agent/workflow-improvement-planner.md) | `operations-agent` | Claude 채팅 |
| [나만의 버킷리스트 앱 만들기](../../playbooks/personal-agent/build-a-custom-bucket-list-app.md) | `personal-agent` | Claude 채팅 |
| [인터랙티브 도해 도구 구축](../../playbooks/personal-agent/build-interactive-diagram-tools.md) | `personal-agent` | Claude 채팅 |
| [나만의 웹페이지 만들기](../../playbooks/personal-agent/create-a-custom-webpage.md) | `personal-agent` | Claude 채팅 |
| [디지털 레시피 카드 만들기](../../playbooks/personal-agent/create-digital-recipe-cards.md) | `personal-agent` | Claude 채팅 |
| [피드백 있는 토론 연습](../../playbooks/personal-agent/debate-practice-with-feedback.md) | `personal-agent` | Claude 채팅 |
| [지역 채집 가이드 설계](../../playbooks/personal-agent/design-a-local-foraging-guide.md) | `personal-agent` | Claude 채팅 |
| [이해도를 지도화하고 빈틈으로 수업 만들기](../../playbooks/personal-agent/map-your-understanding-and-build-lessons-from-the-gaps.md) | `personal-agent` | Claude 채팅 |
| [영감을 디자인 계획으로](../../playbooks/personal-agent/turn-inspiration-to-design-plans.md) | `personal-agent` | Claude 채팅 |
| [대화로 보조금 선택지 검토](../../playbooks/research-agent/work-through-grant-options-in-chat-with-claude.md) | `research-agent` | Claude 채팅 |
| [프로세스 플로차트 만들기](../../playbooks/workplace-agent/create-a-process-flowchart.md) | `workplace-agent` | Claude 채팅 |
| [Claude가 해줄 수 있는 일 알아보기](../../playbooks/workplace-agent/explore-what-claude-can-do-for-you.md) | `workplace-agent` | Claude 채팅 |
| [캠페인 목표에 실제로 필요한 것](../../playbooks/workplace-agent/see-what-your-campaign-goal-actually-requires.md) | `workplace-agent` | Claude 채팅 |
| [기부자 유지가 신규 확보보다 나은 이유](../../playbooks/workplace-agent/see-why-donor-retention-beats-acquisition.md) | `workplace-agent` | Claude 채팅 |
| [변화 이론 시각화](../../playbooks/workplace-agent/see-your-theory-of-change-in-chat-with-claude.md) | `workplace-agent` | Claude 채팅 |
