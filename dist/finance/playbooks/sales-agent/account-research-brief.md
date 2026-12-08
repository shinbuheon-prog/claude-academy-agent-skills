---
id: account-research-brief
title: "아카운트 리서치"
owner_agent: sales-agent
surface: cowork
phase: 1
primary_skill: research-brief
secondary_skills: []
quality_gates: ["source-verifier"]
connectors: ["고객 관리 시스템(CRM)"]
tags: ["account-research", "crm", "prospecting"]
estimated_minutes: 10
level: 입문
source: https://academy.claude.com/ja/use-cases/account-research-brief
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 아카운트 리서치

> 무엇이 바뀌었고 우리가 어디에 맞는지 정리한 1페이지 브리프.

**이 조직에서의 용도:** 연기금·공제회·판매사 등 기관 고객 미팅 전 브리프

| 항목 | 값 |
|---|---|
| 도입 단계 | 1단계 PoC |
| 담당 에이전트 | [`sales-agent`](../../agents/sales-agent.md) — 영업·마케팅 |
| 실행 환경 | Cowork |
| 주 스킬 | [`research-brief`](../../skills/research-brief/SKILL.md) — 리서치 브리프 |
| 필요 연결 | 고객 관리 시스템(CRM) |
| 예상 소요 | 10분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/account-research-brief) |

## 실행 흐름

주 스킬 `research-brief`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 질문을 3~5개 하위 질문으로 쪼갠다
2. 내부 데이터(CRM·메일·문서) → 외부(웹·공시) 순으로 수집한다
3. 각 사실에 출처를 붙이고 날짜를 기록한다
4. '무엇이 바뀌었나 / 우리에게 왜 중요한가 / 다음 행동' 구조로 요약한다

## 참조 양식

- [`institutional-client-brief.md`](../../skills/research-brief/references/institutional-client-brief.md)

## 입력

- 조사 대상(회사·시장·주제·상대방)
- 목적(상담·투자·의사결정)
- 접근 가능한 커넥터(CRM, Drive, 웹)

## 산출물

- 1페이지 브리프(Markdown/Doc) + 출처 목록

## 품질 게이트

- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
