---
name: research-brief
description: "흩어진 내·외부 정보를 모아 의사결정용 1~2페이지 브리프로 압축한다. 예: 과학부터 재무제표까지 기업 평가, 법률 리서치, 고객 페르소나 구축, 벤더 협상 준비."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 리서치 브리프 (`research-brief`)

흩어진 내·외부 정보를 모아 의사결정용 1~2페이지 브리프로 압축한다.

Academy 유스케이스 **16건**의 주 스킬. 부서 분포: 영업 4, 개인 3, 리서치·데이터 2, 공통 업무 2, 재무 1, 법무 1, 마케팅 1, 운영 1, 제품 1.

## 입력

- 조사 대상(회사·시장·주제·상대방)
- 목적(상담·투자·의사결정)
- 접근 가능한 커넥터(CRM, Drive, 웹)

## 절차

1. 질문을 3~5개 하위 질문으로 쪼갠다
2. 내부 데이터(CRM·메일·문서) → 외부(웹·공시) 순으로 수집한다
3. 각 사실에 출처를 붙이고 날짜를 기록한다
4. '무엇이 바뀌었나 / 우리에게 왜 중요한가 / 다음 행동' 구조로 요약한다

## 산출물

- 1페이지 브리프(Markdown/Doc) + 출처 목록

## 품질 게이트

- `source-verifier` (출처 검증자)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [과학부터 재무제표까지 기업 평가](../../playbooks/finance-agent/evaluate-a-company-from-the-science-to-the-balance-sheet.md) | `finance-agent` | Claude 채팅 |
| [법률 리서치](../../playbooks/legal-agent/legal-research-memo.md) | `legal-agent` | Cowork |
| [고객 페르소나 구축](../../playbooks/marketing-agent/build-customer-personas.md) | `marketing-agent` | Claude 채팅 |
| [벤더 협상 준비](../../playbooks/operations-agent/vendor-negotiation.md) | `operations-agent` | Cowork |
| [여행지 조사와 비교](../../playbooks/personal-agent/research-and-compare-travel-destinations.md) | `personal-agent` | Claude 채팅 |
| [Claude와 마음 담은 선물 고르기](../../playbooks/personal-agent/thoughtful-gift-giving-with-claude.md) | `personal-agent` | Claude 채팅 |
| [메시지 스레드를 조사된 메모로](../../playbooks/personal-agent/turn-text-threads-to-researched-notes.md) | `personal-agent` | Claude 채팅 |
| [경쟁 분석과 포지셔닝 갭](../../playbooks/product-agent/competitive-teardown.md) | `product-agent` | Cowork |
| [문헌 리뷰 계획](../../playbooks/research-agent/plan-your-literature-review.md) | `research-agent` | Claude 채팅 |
| [이동 시간을 리서치 시간으로](../../playbooks/research-agent/turn-transit-time-into-research-time.md) | `research-agent` | Claude 채팅 |
| [아카운트 리서치](../../playbooks/sales-agent/account-research-brief.md) | `sales-agent` | Cowork |
| [배틀카드 라이브러리 구축](../../playbooks/sales-agent/build-a-battle-card-library.md) | `sales-agent` | Claude 채팅 |
| [상담 준비](../../playbooks/sales-agent/call-prep-sheet.md) | `sales-agent` | Cowork |
| [영업 상담 준비](../../playbooks/sales-agent/prepare-for-sales-deals.md) | `sales-agent` | Claude 채팅 |
| [선택지 비교·분석](../../playbooks/workplace-agent/compare-and-analyze-competing-options.md) | `workplace-agent` | Claude 채팅 |
| [조사로 시장 규모 산정](../../playbooks/workplace-agent/size-a-market-using-your-research.md) | `workplace-agent` | Cowork |
