---
name: reconciliation
description: "두 개 이상의 원천을 맞대어 차이를 찾고, 문서에서 장부 항목을 추출한다. 예: 분개 대사와 작성, 계좌 간 거래 대사."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 대사·추출 (`reconciliation`)

두 개 이상의 원천을 맞대어 차이를 찾고, 문서에서 장부 항목을 추출한다.

유스케이스 **2건**의 주 스킬. 부서 분포: 재무·경영지원 2.

## 입력

- 비교 원천(원장, 은행, HRIS, 계약서)
- 매칭 키와 허용 오차

## 절차

1. 원천별 정규화(날짜·통화·ID)
2. 키 매칭 → 불일치 분류(누락·금액·시점)
3. 불일치마다 원인 가설과 수정 분개/조치 제안
4. 증빙 링크를 남긴다

## 산출물

- 대사표 + 불일치 목록 + 제안 분개

## 품질 게이트

- `source-verifier` (출처 검증자)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [분개 대사와 작성](../../playbooks/finance-ops-agent/recon-journal-entries.md) | `finance-ops-agent` | Cowork | 2단계 확대 |
| [계좌 간 거래 대사](../../playbooks/finance-ops-agent/reconcile-transactions-across-your-accounts.md) | `finance-ops-agent` | Cowork | 2단계 확대 |
