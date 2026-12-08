---
id: analyze-fundraising-performance
title: "모금 성과 분석"
owner_agent: marketing-agent
surface: chat
primary_skill: data-analysis
secondary_skills: []
quality_gates: ["source-verifier"]
connectors: ["Excel"]
tags: ["fundraising", "roi-analysis", "excel", "channel-performance"]
estimated_minutes: 17
level: 입문
source: https://academy.claude.com/ja/use-cases/analyze-fundraising-performance
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 모금 성과 분석

> 이메일·이벤트·우편·소셜 채널 성과를 비교해 자원 배분을 최적화한다.

| 항목 | 값 |
|---|---|
| 담당 에이전트 | [`marketing-agent`](../../agents/marketing-agent.md) — 마케팅 |
| 실행 환경 | Claude 채팅 |
| 주 스킬 | [`data-analysis`](../../skills/data-analysis/SKILL.md) — 데이터 분석·시각화 |
| 필요 연결 | Excel |
| 예상 소요 | 17분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/analyze-fundraising-performance) |

## 실행 흐름

주 스킬 `data-analysis`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 데이터 구조와 품질부터 확인한다(결측·단위·기간)
2. 질문을 지표 정의로 바꾼다
3. 계산은 코드로 실행해 재현 가능하게 남긴다
4. 차트 + '그래서 무엇'을 2~3문장으로 붙인다

## 입력

- 데이터 원천(파일, SQL, 분석 도구)
- 답할 질문
- 비교 기준(목표·전기·벤치마크)

## 산출물

- 차트/대시보드 + 분석 노트(쿼리·코드 포함)

## 품질 게이트

- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
