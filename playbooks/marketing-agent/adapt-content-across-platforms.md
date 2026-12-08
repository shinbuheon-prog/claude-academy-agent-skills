---
id: adapt-content-across-platforms
title: "콘텐츠를 플랫폼별로 변환"
owner_agent: marketing-agent
surface: chat
primary_skill: content-voice
secondary_skills: []
quality_gates: ["editor"]
connectors: []
tags: ["content-repurposing", "social-media", "brand-voice"]
estimated_minutes: 14
level: 입문
source: https://academy.claude.com/ja/use-cases/adapt-content-across-platforms
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 콘텐츠를 플랫폼별로 변환

> 하나의 콘텐츠를 플랫폼·청중에 맞춘 여러 형식으로 바꾼다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`marketing-agent`](../../agents/marketing-agent.md) — 마케팅 |
| 실행 환경 | Claude 채팅 |
| 주 스킬 | [`content-voice`](../../skills/content-voice/SKILL.md) — 브랜드·문체 콘텐츠 |
| 필요 연결 | 없음(대화·업로드 파일만) |
| 예상 소요 | 14분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/adapt-content-across-platforms) |

## 실행 흐름

주 스킬 `content-voice`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 샘플에서 문체 규칙을 추출해 스킬로 저장한다
2. 채널별 길이·형식 규칙을 붙인다
3. 원본을 채널별로 변환한다
4. 브랜드 규칙 위반을 자체 점검한다

## 입력

- 브랜드 가이드/과거 글 샘플
- 채널(블로그·SNS·메일)
- 원본 콘텐츠

## 산출물

- 채널별 콘텐츠 세트 + 브랜드/문체 스킬 파일

## 품질 게이트

- [`editor`](../../agents/quality/editor.md) — 레이아웃과 논리 구성, 길이, 용어를 독자 기준으로 정리한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
