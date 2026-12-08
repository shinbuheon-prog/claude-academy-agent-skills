---
name: deck-and-report
description: "분석 결과나 현황을 경영진·고객용 슬라이드나 리포트로 시각화한다. 예: 차이 분석을 경영진 슬라이드로, 도구에서 인사이트를 모아 덱 만들기, 영업 제안 발표 자료 만들기."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 발표 자료·정기 리포트 (`deck-and-report`)

분석 결과나 현황을 경영진·고객용 슬라이드나 리포트로 시각화한다.

유스케이스 **3건**의 주 스킬. 부서 분포: 재무·경영지원 1, 리서치 1, 영업·마케팅 1.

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

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [차이 분석을 경영진 슬라이드로](../../playbooks/finance-ops-agent/variance-exec-slides.md) | `finance-ops-agent` | Cowork | 2단계 확대 |
| [도구에서 인사이트를 모아 덱 만들기](../../playbooks/research-agent/source-insights-from-your-tools-to-build-a-deck.md) | `research-agent` | Cowork | 2단계 확대 |
| [영업 제안 발표 자료 만들기](../../playbooks/sales-agent/create-a-sales-proposal-presentation.md) | `sales-agent` | Claude 채팅 | 2단계 확대 |
