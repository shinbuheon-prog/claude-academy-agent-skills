---
name: document-drafting
description: "메모·PRD·설계 문서·정책·가이드처럼 정해진 형식의 문서를 근거 자료로부터 작성한다. 예: AI 정책 만들기, 신규 입사자 온보딩 가이드, 장애 포스트모템 작성, 설계 문서·RFC 작성."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 문서 초안 작성 (`document-drafting`)

메모·PRD·설계 문서·정책·가이드처럼 정해진 형식의 문서를 근거 자료로부터 작성한다.

유스케이스 **5건**의 주 스킬. 부서 분포: 연구개발 2, 운영·IT 1, 인사 1, 생산·품질 1.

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

## 참조 양식

작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.

- [`references/ai-policy-outline.md`](references/ai-policy-outline.md)
- [`references/quality-issue-report-8d.md`](references/quality-issue-report-8d.md)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [AI 정책 만들기](../../playbooks/operations-agent/generate-an-ai-policy.md) | `operations-agent` | Claude 채팅 | 1단계 PoC |
| [신규 입사자 온보딩 가이드](../../playbooks/people-agent/create-new-hire-onboarding-guides.md) | `people-agent` | Claude 채팅 | 1단계 PoC |
| [장애 포스트모템 작성](../../playbooks/production-quality-agent/incident-postmortem.md) | `production-quality-agent` | Cowork | 1단계 PoC |
| [설계 문서·RFC 작성](../../playbooks/rnd-agent/design-doc.md) | `rnd-agent` | Cowork | 2단계 확대 |
| [문제 정의서에서 PRD 작성](../../playbooks/rnd-agent/prd-from-a-one-pager.md) | `rnd-agent` | Cowork | 2단계 확대 |
