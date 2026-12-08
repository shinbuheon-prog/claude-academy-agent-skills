---
id: grant-proposal-assembly-line
title: "보조금 제안서 조립 라인"
owner_agent: workplace-agent
surface: chat
primary_skill: document-drafting
secondary_skills: []
quality_gates: ["red-team-reviewer", "source-verifier", "editor"]
connectors: []
tags: ["grant-writing", "fundraising", "content-library", "proposal-drafting"]
estimated_minutes: 20
level: 입문
source: https://academy.claude.com/ja/use-cases/grant-proposal-assembly-line
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 보조금 제안서 조립 라인

> 과거 제안서로 모듈형 콘텐츠 라이브러리를 만들어 신청서를 빠르게 완성한다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`workplace-agent`](../../agents/workplace-agent.md) — 공통 업무 |
| 실행 환경 | Claude 채팅 |
| 주 스킬 | [`document-drafting`](../../skills/document-drafting/SKILL.md) — 문서 초안 작성 |
| 필요 연결 | 없음(대화·업로드 파일만) |
| 예상 소요 | 20분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/grant-proposal-assembly-line) |

## 실행 흐름

주 스킬 `document-drafting`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 독자 기준으로 목차를 먼저 합의한다
2. 섹션별로 근거를 붙여 채운다
3. 결정이 필요한 쟁점은 별도 표시한다
4. 편집 패스로 길이·논리·용어를 다듬는다

## 입력

- 원천 자료(원페이저, 스레드, 데이터, 템플릿)
- 독자와 목적
- 조직 템플릿·문체

## 산출물

- 문서(Doc/Markdown/Word) + 미결 쟁점 목록

## 품질 게이트

- [`red-team-reviewer`](../../agents/quality/red-team-reviewer.md) — 결론·가정·논리의 약점을 반대 입장에서 공격하고 반례를 제시한다.
- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.
- [`editor`](../../agents/quality/editor.md) — 레이아웃과 논리 구성, 길이, 용어를 독자 기준으로 정리한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
