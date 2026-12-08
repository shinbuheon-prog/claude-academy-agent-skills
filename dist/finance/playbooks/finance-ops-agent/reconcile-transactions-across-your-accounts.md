---
id: reconcile-transactions-across-your-accounts
title: "계좌 간 거래 대사"
owner_agent: finance-ops-agent
surface: cowork
phase: 2
primary_skill: reconciliation
secondary_skills: []
quality_gates: ["source-verifier"]
connectors: ["로컬 폴더"]
tags: ["reconciliation", "bookkeeping", "local-files"]
estimated_minutes: 13
level: 입문
source: https://academy.claude.com/ja/use-cases/reconcile-transactions-across-your-accounts
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 계좌 간 거래 대사

> 은행 내역과 원장을 맞춰 불일치를 찾고 주석 달린 대사 보고서를 낸다.

| 항목 | 값 |
|---|---|
| 도입 단계 | 2단계 확대 |
| 담당 에이전트 | [`finance-ops-agent`](../../agents/finance-ops-agent.md) — 재무·경영지원 |
| 실행 환경 | Cowork |
| 주 스킬 | [`reconciliation`](../../skills/reconciliation/SKILL.md) — 대사·추출 |
| 필요 연결 | 로컬 폴더 |
| 예상 소요 | 13분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/reconcile-transactions-across-your-accounts) |

## 실행 흐름

주 스킬 `reconciliation`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 원천별 정규화(날짜·통화·ID)
2. 키 매칭 → 불일치 분류(누락·금액·시점)
3. 불일치마다 원인 가설과 수정 분개/조치 제안
4. 증빙 링크를 남긴다

## 입력

- 비교 원천(원장, 은행, HRIS, 계약서)
- 매칭 키와 허용 오차

## 산출물

- 대사표 + 불일치 목록 + 제안 분개

## 품질 게이트

- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
