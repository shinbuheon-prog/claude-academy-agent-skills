---
name: synthesis-themes
description: "피드백·녹취·스레드·설문처럼 양이 많은 비정형 텍스트에서 주제와 우선순위를 뽑는다. 예: 흩어진 스레드로 디자인 사양서, 사용자 인터뷰를 조사 결과로 통합, 디스커버리 타임라인 추적과 패턴 분석, 몰입도 조사에서 액션 플랜으로."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 다건 통합·주제 추출 (`synthesis-themes`)

피드백·녹취·스레드·설문처럼 양이 많은 비정형 텍스트에서 주제와 우선순위를 뽑는다.

Academy 유스케이스 **11건**의 주 스킬. 부서 분포: 디자인 2, 인사 2, 제품 2, 리서치·데이터 2, 법무 1, 영업 1, 공통 업무 1.

## 입력

- 원천 데이터(설문, 통화 녹취, Slack 스레드, 인터뷰 노트)
- 분석 관점(제품·영업·조직)

## 절차

1. 원천을 한곳에 모으고 출처 ID를 유지한다
2. 주제 코딩 → 빈도·강도로 묶는다
3. 주제별 대표 인용과 반례를 함께 남긴다
4. 우선순위와 권장 액션(결정 사항)을 제안한다

## 산출물

- 주제 맵 + 우선순위 표 + 인용 근거

## 품질 게이트

- `red-team-reviewer` (레드팀 리뷰어)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [흩어진 스레드로 디자인 사양서](../../playbooks/design-agent/design-spec-from-threads.md) | `design-agent` | Cowork |
| [사용자 인터뷰를 조사 결과로 통합](../../playbooks/design-agent/uxr-synthesis.md) | `design-agent` | Cowork |
| [디스커버리 타임라인 추적과 패턴 분석](../../playbooks/legal-agent/track-discovery-timelines-and-analyze-patterns.md) | `legal-agent` | Claude 채팅 |
| [몰입도 조사에서 액션 플랜으로](../../playbooks/people-agent/engagement-survey-themes.md) | `people-agent` | Cowork |
| [면접 디브리프 통합](../../playbooks/people-agent/interview-debrief.md) | `people-agent` | Cowork |
| [사용자 피드백 패턴 분석](../../playbooks/product-agent/analyze-patterns-in-user-feedback.md) | `product-agent` | Claude 채팅 |
| [피드백을 우선 주제로 통합](../../playbooks/product-agent/feedback-synthesis.md) | `product-agent` | Cowork |
| [대화 중 문헌 리뷰 지도 그리기](../../playbooks/research-agent/map-your-lit-review-mid-conversation.md) | `research-agent` | Claude 채팅 |
| [모든 피드백 채널에서 주제 찾기](../../playbooks/research-agent/surface-themes-from-all-your-feedback-channels.md) | `research-agent` | Cowork |
| [통화 기록 주제 추출](../../playbooks/sales-agent/transcript-themes.md) | `sales-agent` | Cowork |
| [스레드에서 의사결정 문서로](../../playbooks/workplace-agent/thread-to-decision.md) | `workplace-agent` | Cowork |
