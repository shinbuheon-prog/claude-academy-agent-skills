---
name: data-analysis
description: "CSV·스프레드시트·웨어하우스·대시보드의 숫자를 분석해 차트와 해석을 만든다. 예: 차이 설명하기, 결론 전에 데이터 차트로 보기, 원데이터로 통계 검증."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 데이터 분석·시각화 (`data-analysis`)

CSV·스프레드시트·웨어하우스·대시보드의 숫자를 분석해 차트와 해석을 만든다.

유스케이스 **3건**의 주 스킬. 부서 분포: 재무·원가 1, 생산·품질 1, 연구개발 1.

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

## 참조 양식

작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.

- [`references/cost-variance-commentary.md`](references/cost-variance-commentary.md)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [차이 설명하기](../../playbooks/finance-agent/explain-a-variance.md) | `finance-agent` | Cowork | 1단계 PoC |
| [결론 전에 데이터 차트로 보기](../../playbooks/production-quality-agent/chart-your-data-before-you-commit.md) | `production-quality-agent` | Claude 채팅 | 2단계 확대 |
| [원데이터로 통계 검증](../../playbooks/rnd-agent/verify-statistics-from-raw-data.md) | `rnd-agent` | Claude 채팅 | 2단계 확대 |
