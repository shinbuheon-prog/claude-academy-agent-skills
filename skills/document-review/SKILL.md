---
name: document-review
description: "기준(플레이북·가이드라인·규정) 대비 문서나 자산을 점검해 이탈 항목과 수정안을 낸다. 예: 경쟁 티어다운과 휴리스틱 평가, 디자인 시스템 드리프트 리뷰, 패턴 일관성 감사, 계약서 레드라인."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->

# 문서 검토·감사 (`document-review`)

기준(플레이북·가이드라인·규정) 대비 문서나 자산을 점검해 이탈 항목과 수정안을 낸다.

Academy 유스케이스 **15건**의 주 스킬. 부서 분포: 법무 8, 디자인 3, 마케팅 1, 운영 1, 제품 1, 영업 1.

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

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 |
|---|---|---|
| [경쟁 티어다운과 휴리스틱 평가](../../playbooks/design-agent/design-heuristic-audit.md) | `design-agent` | Cowork |
| [디자인 시스템 드리프트 리뷰](../../playbooks/design-agent/design-police.md) | `design-agent` | Cowork |
| [패턴 일관성 감사](../../playbooks/design-agent/pattern-consistency-audit.md) | `design-agent` | Cowork |
| [계약서 레드라인](../../playbooks/legal-agent/contract-playbook-review.md) | `legal-agent` | Cowork |
| [계약서 수정안과 협상](../../playbooks/legal-agent/contract-redlining-and-negotiation.md) | `legal-agent` | Claude 채팅 |
| [M&A 실사](../../playbooks/legal-agent/data-room-diligence.md) | `legal-agent` | Cowork |
| [대량 NDA 분류](../../playbooks/legal-agent/nda-review.md) | `legal-agent` | Cowork |
| [프로젝트로 법무 워크플로 정리](../../playbooks/legal-agent/organize-your-legal-workflows-using-projects.md) | `legal-agent` | Claude 채팅 |
| [외부 변호사 관리](../../playbooks/legal-agent/outside-counsel-review.md) | `legal-agent` | Cowork |
| [컴플라이언스 감사용 문서 정리](../../playbooks/legal-agent/prep-scattered-documents-for-a-compliance-audit.md) | `legal-agent` | Cowork |
| [규제와 컴플라이언스](../../playbooks/legal-agent/regulatory-analysis.md) | `legal-agent` | Cowork |
| [가이드라인 기준 비주얼 자산 감사](../../playbooks/marketing-agent/audit-a-folder-of-visual-assets-against-your-guidelines.md) | `marketing-agent` | Cowork |
| [벤더 리스크 리뷰](../../playbooks/operations-agent/vendor-risk-review.md) | `operations-agent` | Cowork |
| [출시 준비 점검](../../playbooks/product-agent/launch-readiness.md) | `product-agent` | Cowork |
| [갱신 리스크 감사](../../playbooks/sales-agent/renewal-risk-audit.md) | `sales-agent` | Cowork |
