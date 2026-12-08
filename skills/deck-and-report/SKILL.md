---
name: deck-and-report
description: "분석 결과나 현황을 경영진·고객용 슬라이드나 리포트로 시각화한다. 예: 리서치를 발표로, 차이 분석을 경영진 슬라이드로, 광고 성과 요약, 지표 심층 분석을 내러티브로."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 발표 자료·정기 리포트 (`deck-and-report`)

분석 결과나 현황을 경영진·고객용 슬라이드나 리포트로 시각화한다.

Academy 유스케이스 **10건**의 주 스킬. 부서 분포: 공통 업무 4, 영업 2, 교육 1, 재무 1, 마케팅 1, 제품 1.

## 입력

- 분석 결과·지표
- 청중과 발표 상황
- 브랜드 템플릿

## 절차

1. 핵심 메시지 3개를 먼저 정한다
2. 메시지당 근거 차트 1개로 스토리라인을 짠다
3. 숫자는 원천과 대조한다
4. 레이아웃·가독성 검수 후 내보낸다

## 산출물

- 슬라이드(Slides/PPTX) 또는 리포트 + 발표 노트

## 품질 게이트

- `source-verifier` (출처 검증자)
- `editor` (편집자)
- `visualizer` (시각화 담당)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [리서치를 발표로](../../playbooks/education-agent/turn-research-into-presentations.md) | `education-agent` | Claude 채팅 |
| [차이 분석을 경영진 슬라이드로](../../playbooks/finance-agent/variance-exec-slides.md) | `finance-agent` | Cowork |
| [광고 성과 요약](../../playbooks/marketing-agent/ad-performance-recap.md) | `marketing-agent` | Cowork |
| [지표 심층 분석을 내러티브로](../../playbooks/product-agent/metrics-narrative.md) | `product-agent` | Cowork |
| [영업 제안 발표 자료 만들기](../../playbooks/sales-agent/create-a-sales-proposal-presentation.md) | `sales-agent` | Claude 채팅 |
| [영업 리포트 만들기](../../playbooks/sales-agent/create-sales-reports.md) | `sales-agent` | Claude 채팅 |
| [프로젝트 현황 보고서 생성](../../playbooks/workplace-agent/generate-project-status-reports.md) | `workplace-agent` | Claude 채팅 |
| [도구에서 인사이트를 모아 덱 만들기](../../playbooks/workplace-agent/source-insights-from-your-tools-to-build-a-deck.md) | `workplace-agent` | Cowork |
| [프로그램 데이터 시각화](../../playbooks/workplace-agent/visualize-program-data.md) | `workplace-agent` | Claude 채팅 |
| [임팩트 리포트 작성](../../playbooks/workplace-agent/write-an-impact-report.md) | `workplace-agent` | Claude 채팅 |
