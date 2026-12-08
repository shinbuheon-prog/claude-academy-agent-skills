---
name: research-brief
description: "흩어진 내·외부 정보를 모아 의사결정용 1~2페이지 브리프로 압축한다. 예: 선택지 비교·분석, 벤더 협상 준비, 경쟁 분석과 포지셔닝 갭, 아카운트 리서치."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 리서치 브리프 (`research-brief`)

흩어진 내·외부 정보를 모아 의사결정용 1~2페이지 브리프로 압축한다.

유스케이스 **6건**의 주 스킬. 부서 분포: 영업·마케팅 3, 구매·SCM 2, 연구개발 1.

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

## 참조 양식

작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.

- [`references/supplier-quote-comparison.md`](references/supplier-quote-comparison.md)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [선택지 비교·분석](../../playbooks/procurement-scm-agent/compare-and-analyze-competing-options.md) | `procurement-scm-agent` | Claude 채팅 | 1단계 PoC |
| [벤더 협상 준비](../../playbooks/procurement-scm-agent/vendor-negotiation.md) | `procurement-scm-agent` | Cowork | 1단계 PoC |
| [경쟁 분석과 포지셔닝 갭](../../playbooks/rnd-agent/competitive-teardown.md) | `rnd-agent` | Cowork | 2단계 확대 |
| [아카운트 리서치](../../playbooks/sales-agent/account-research-brief.md) | `sales-agent` | Cowork | 1단계 PoC |
| [배틀카드 라이브러리 구축](../../playbooks/sales-agent/build-a-battle-card-library.md) | `sales-agent` | Claude 채팅 | 2단계 확대 |
| [상담 준비](../../playbooks/sales-agent/call-prep-sheet.md) | `sales-agent` | Cowork | 2단계 확대 |
