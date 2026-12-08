---
name: content-voice
description: "브랜드 가이드나 개인 문체를 스킬로 고정해 채널별 콘텐츠를 일관되게 만든다. 예: 브랜드를 스킬로 만들기, 교과서 한 페이지를 읽기 수준별로 변환, 콘텐츠를 플랫폼별로 변환, 브랜드 자산 만들기."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 브랜드·문체 콘텐츠 (`content-voice`)

브랜드 가이드나 개인 문체를 스킬로 고정해 채널별 콘텐츠를 일관되게 만든다.

Academy 유스케이스 **9건**의 주 스킬. 부서 분포: 마케팅 5, 디자인 1, 교육 1, 개인 1, 공통 업무 1.

## 입력

- 브랜드 가이드/과거 글 샘플
- 채널(블로그·SNS·메일)
- 원본 콘텐츠

## 절차

1. 샘플에서 문체 규칙을 추출해 스킬로 저장한다
2. 채널별 길이·형식 규칙을 붙인다
3. 원본을 채널별로 변환한다
4. 브랜드 규칙 위반을 자체 점검한다

## 산출물

- 채널별 콘텐츠 세트 + 브랜드/문체 스킬 파일

## 품질 게이트

- `editor` (편집자)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [브랜드를 스킬로 만들기](../../playbooks/design-agent/brand-guidelines-skill.md) | `design-agent` | Cowork |
| [교과서 한 페이지를 읽기 수준별로 변환](../../playbooks/education-agent/adapt-a-standard-textbook-page-to-every-reading-level.md) | `education-agent` | Cowork |
| [콘텐츠를 플랫폼별로 변환](../../playbooks/marketing-agent/adapt-content-across-platforms.md) | `marketing-agent` | Claude 채팅 |
| [브랜드 자산 만들기](../../playbooks/marketing-agent/create-brand-assets.md) | `marketing-agent` | Claude 채팅 |
| [브랜드에 맞는 콘텐츠 작성](../../playbooks/marketing-agent/on-brand-content.md) | `marketing-agent` | Cowork |
| [브랜드 가이드라인을 스킬로 패키징](../../playbooks/marketing-agent/package-your-brand-guidelines-in-a-skill.md) | `marketing-agent` | Claude 채팅 |
| [채널 간 콘텐츠 재활용](../../playbooks/marketing-agent/repurpose-content.md) | `marketing-agent` | Cowork |
| [스킬로 Claude 디자인 품질 올리기](../../playbooks/personal-agent/elevate-claudes-design-using-skills.md) | `personal-agent` | Claude 채팅 |
| [내 문체로 쓰기](../../playbooks/workplace-agent/my-voice.md) | `workplace-agent` | Cowork |
