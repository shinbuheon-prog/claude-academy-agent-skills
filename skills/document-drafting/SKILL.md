---
name: document-drafting
description: "메모·PRD·설계 문서·정책·가이드처럼 정해진 형식의 문서를 근거 자료로부터 작성한다. 예: 맞춤 강의 자료 만들기, 설계 문서·RFC 작성, 팀원 성과 리뷰 작성, 장애 포스트모템 작성."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 문서 초안 작성 (`document-drafting`)

메모·PRD·설계 문서·정책·가이드처럼 정해진 형식의 문서를 근거 자료로부터 작성한다.

Academy 유스케이스 **25건**의 주 스킬. 부서 분포: 엔지니어링 5, 공통 업무 5, 인사 4, 재무 3, 마케팅 2, 운영 2, 개인 2, 교육 1, 제품 1.

## 입력

- 원천 자료(원페이저, 스레드, 데이터, 템플릿)
- 독자와 목적
- 조직 템플릿·문체

## 절차

1. 독자 기준으로 목차를 먼저 합의한다
2. 섹션별로 근거를 붙여 채운다
3. 결정이 필요한 쟁점은 별도 표시한다
4. 편집 패스로 길이·논리·용어를 다듬는다

## 산출물

- 문서(Doc/Markdown/Word) + 미결 쟁점 목록

## 품질 게이트

- `red-team-reviewer` (레드팀 리뷰어)
- `source-verifier` (출처 검증자)
- `editor` (편집자)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [맞춤 강의 자료 만들기](../../playbooks/education-agent/create-custom-course-materials.md) | `education-agent` | Claude 채팅 |
| [설계 문서·RFC 작성](../../playbooks/engineering-agent/design-doc.md) | `engineering-agent` | Cowork |
| [팀원 성과 리뷰 작성](../../playbooks/engineering-agent/eng-performance-reviews.md) | `engineering-agent` | Cowork |
| [장애 포스트모템 작성](../../playbooks/engineering-agent/incident-postmortem.md) | `engineering-agent` | Cowork |
| [온콜 인수인계 브리프](../../playbooks/engineering-agent/oncall-handoff-brief.md) | `engineering-agent` | Cowork |
| [스프린트 회고와 온콜 인계](../../playbooks/engineering-agent/sprint-retro-handoff.md) | `engineering-agent` | Cowork |
| [Excel로 크레딧 메모 작성](../../playbooks/finance-agent/draft-a-credit-memo-from-spreads-and-statements-with-claude-for-excel.md) | `finance-agent` | Cowork |
| [투자 메모 작성](../../playbooks/finance-agent/draft-investment-memos.md) | `finance-agent` | Claude 채팅 |
| [SOX·내부통제 문서화](../../playbooks/finance-agent/sox-controls-doc.md) | `finance-agent` | Cowork |
| [캠페인 브리프 작성](../../playbooks/marketing-agent/campaign-brief.md) | `marketing-agent` | Cowork |
| [경쟁 비교 문서 작성](../../playbooks/marketing-agent/competitor-comparison.md) | `marketing-agent` | Cowork |
| [자원봉사자 관리 체계 만들기](../../playbooks/operations-agent/create-a-volunteer-management-system.md) | `operations-agent` | Claude 채팅 |
| [고객지원 장애 포스트모템](../../playbooks/operations-agent/support-incident-postmortem.md) | `operations-agent` | Cowork |
| [신규 입사자 온보딩 가이드](../../playbooks/people-agent/create-new-hire-onboarding-guides.md) | `people-agent` | Claude 채팅 |
| [오퍼 프로세스](../../playbooks/people-agent/offer-process.md) | `people-agent` | Cowork |
| [신규 포지션 오픈](../../playbooks/people-agent/open-new-role.md) | `people-agent` | Cowork |
| [성과 평가 관리자](../../playbooks/people-agent/performance-review-admin.md) | `people-agent` | Cowork |
| [일자별 여행 일정 만들기](../../playbooks/personal-agent/create-a-daily-travel-itinerary.md) | `personal-agent` | Claude 채팅 |
| [건강·운동 메모 만들기](../../playbooks/personal-agent/create-health-and-exercise-notes.md) | `personal-agent` | Claude 채팅 |
| [문제 정의서에서 PRD 작성](../../playbooks/product-agent/prd-from-a-one-pager.md) | `product-agent` | Cowork |
| [사내 뉴스레터 만들기](../../playbooks/workplace-agent/create-a-company-newsletter.md) | `workplace-agent` | Claude 채팅 |
| [입력 가능한 PDF 양식 만들기](../../playbooks/workplace-agent/create-interactive-pdf-forms.md) | `workplace-agent` | Claude 채팅 |
| [프로그램 툴킷 개발](../../playbooks/workplace-agent/develop-a-program-toolkit.md) | `workplace-agent` | Claude 채팅 |
| [AI 정책 만들기](../../playbooks/workplace-agent/generate-an-ai-policy.md) | `workplace-agent` | Claude 채팅 |
| [보조금 제안서 조립 라인](../../playbooks/workplace-agent/grant-proposal-assembly-line.md) | `workplace-agent` | Claude 채팅 |
