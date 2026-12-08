---
id: track-discovery-timelines-and-analyze-patterns
title: "디스커버리 타임라인 추적과 패턴 분석"
owner_agent: legal-agent
surface: chat
primary_skill: synthesis-themes
secondary_skills: []
quality_gates: ["red-team-reviewer"]
connectors: []
tags: ["discovery", "litigation", "document-review", "timeline-analysis"]
estimated_minutes: 15
level: 입문
source: https://academy.claude.com/ja/use-cases/track-discovery-timelines-and-analyze-patterns
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 디스커버리 타임라인 추적과 패턴 분석

> 대규모 증거개시 자료의 시간순 기록과 문서 패턴을 만든다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`legal-agent`](../../agents/legal-agent.md) — 법무 |
| 실행 환경 | Claude 채팅 |
| 주 스킬 | [`synthesis-themes`](../../skills/synthesis-themes/SKILL.md) — 다건 통합·주제 추출 |
| 필요 연결 | 없음(대화·업로드 파일만) |
| 예상 소요 | 15분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/track-discovery-timelines-and-analyze-patterns) |

## 실행 흐름

주 스킬 `synthesis-themes`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 원천을 한곳에 모으고 출처 ID를 유지한다
2. 주제 코딩 → 빈도·강도로 묶는다
3. 주제별 대표 인용과 반례를 함께 남긴다
4. 우선순위와 권장 액션(결정 사항)을 제안한다

## 입력

- 원천 데이터(설문, 통화 녹취, Slack 스레드, 인터뷰 노트)
- 분석 관점(제품·영업·조직)

## 산출물

- 주제 맵 + 우선순위 표 + 인용 근거

## 품질 게이트

- [`red-team-reviewer`](../../agents/quality/red-team-reviewer.md) — 결론·가정·논리의 약점을 반대 입장에서 공격하고 반례를 제시한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
