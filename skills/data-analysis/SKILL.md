---
name: data-analysis
description: "CSV·스프레드시트·웨어하우스·대시보드의 숫자를 분석해 차트와 해석을 만든다. 예: 배우면서 공식 적용하기, 결론 전에 데이터 차트로 보기, 클라우드 비용 이상 탐지, 브라우저 차트와 폴더 데이터로 분석."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 데이터 분석·시각화 (`data-analysis`)

CSV·스프레드시트·웨어하우스·대시보드의 숫자를 분석해 차트와 해석을 만든다.

Academy 유스케이스 **13건**의 주 스킬. 부서 분포: 교육 2, 재무 2, 마케팅 2, 리서치·데이터 2, 영업 2, 공통 업무 2, 엔지니어링 1.

## 입력

- 데이터 원천(파일, SQL, 분석 도구)
- 답할 질문
- 비교 기준(목표·전기·벤치마크)

## 절차

1. 데이터 구조와 품질부터 확인한다(결측·단위·기간)
2. 질문을 지표 정의로 바꾼다
3. 계산은 코드로 실행해 재현 가능하게 남긴다
4. 차트 + '그래서 무엇'을 2~3문장으로 붙인다

## 산출물

- 차트/대시보드 + 분석 노트(쿼리·코드 포함)

## 품질 게이트

- `source-verifier` (출처 검증자)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [배우면서 공식 적용하기](../../playbooks/education-agent/apply-a-formula-as-you-learn-it-in-chat-with-claude.md) | `education-agent` | Claude 채팅 |
| [결론 전에 데이터 차트로 보기](../../playbooks/education-agent/chart-your-data-before-you-commit.md) | `education-agent` | Claude 채팅 |
| [클라우드 비용 이상 탐지](../../playbooks/engineering-agent/cloud-cost-anomalies.md) | `engineering-agent` | Cowork |
| [브라우저 차트와 폴더 데이터로 분석](../../playbooks/finance-agent/build-analysis-from-browser-charts-and-folder-data.md) | `finance-agent` | Cowork |
| [차이 설명하기](../../playbooks/finance-agent/explain-a-variance.md) | `finance-agent` | Cowork |
| [캠페인 성과 분석](../../playbooks/marketing-agent/analyze-campaign-performance.md) | `marketing-agent` | Claude 채팅 |
| [모금 성과 분석](../../playbooks/marketing-agent/analyze-fundraising-performance.md) | `marketing-agent` | Claude 채팅 |
| [즉석 데이터 질문 답변](../../playbooks/research-agent/answer-the-adhoc.md) | `research-agent` | Cowork |
| [원데이터로 통계 검증](../../playbooks/research-agent/verify-statistics-from-raw-data.md) | `research-agent` | Claude 채팅 |
| [아카운트 추적](../../playbooks/sales-agent/account-tracking.md) | `sales-agent` | Cowork |
| [파이프라인 리뷰](../../playbooks/sales-agent/pipeline-review.md) | `sales-agent` | Cowork |
| [유전체 데이터 분석](../../playbooks/workplace-agent/genomic-data-analysis.md) | `workplace-agent` | Claude 채팅 |
| [전임상 시험 분석](../../playbooks/workplace-agent/preclinical-study-analysis.md) | `workplace-agent` | Claude 채팅 |
