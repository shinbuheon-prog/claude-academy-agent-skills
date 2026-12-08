---
name: document-review
description: "기준(플레이북·가이드라인·규정) 대비 문서나 자산을 점검해 이탈 항목과 수정안을 낸다. 예: 계약서 레드라인, M&A 실사, 대량 NDA 분류, 컴플라이언스 감사용 문서 정리."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 문서 검토·감사 (`document-review`)

기준(플레이북·가이드라인·규정) 대비 문서나 자산을 점검해 이탈 항목과 수정안을 낸다.

유스케이스 **7건**의 주 스킬. 부서 분포: 법무 3, 리스크·컴플라이언스 3, 영업·마케팅 1.

## 입력

- 검토 대상 문서·자산(폴더 단위 가능)
- 기준 문서(플레이북, 브랜드/디자인 가이드, 규정)
- 허용 범위(필수/권고)

## 절차

1. 기준을 체크리스트로 구조화한다
2. 대상 전수를 체크리스트로 판정한다(통과·이탈·판단 필요)
3. 이탈 항목마다 근거 조항과 수정안(레드라인)을 단다
4. 위험도 순으로 정렬해 사람이 판단할 항목만 위로 올린다

## 산출물

- 판정표 + 레드라인/수정안 + 에스컬레이션 목록

## 품질 게이트

- `red-team-reviewer` (레드팀 리뷰어)
- `source-verifier` (출처 검증자)

## 참조 양식

작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.

- [`references/contract-review-points.md`](references/contract-review-points.md)
- [`references/regulatory-change-checklist.md`](references/regulatory-change-checklist.md)

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [계약서 레드라인](../../playbooks/legal-agent/contract-playbook-review.md) | `legal-agent` | Cowork | 1단계 PoC |
| [M&A 실사](../../playbooks/legal-agent/data-room-diligence.md) | `legal-agent` | Cowork | 2단계 확대 |
| [대량 NDA 분류](../../playbooks/legal-agent/nda-review.md) | `legal-agent` | Cowork | 2단계 확대 |
| [컴플라이언스 감사용 문서 정리](../../playbooks/risk-compliance-agent/prep-scattered-documents-for-a-compliance-audit.md) | `risk-compliance-agent` | Cowork | 1단계 PoC |
| [규제와 컴플라이언스](../../playbooks/risk-compliance-agent/regulatory-analysis.md) | `risk-compliance-agent` | Cowork | 1단계 PoC |
| [벤더 리스크 리뷰](../../playbooks/risk-compliance-agent/vendor-risk-review.md) | `risk-compliance-agent` | Cowork | 2단계 확대 |
| [갱신 리스크 감사](../../playbooks/sales-agent/renewal-risk-audit.md) | `sales-agent` | Cowork | 2단계 확대 |
