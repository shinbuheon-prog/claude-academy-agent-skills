---
id: prep-scattered-documents-for-a-compliance-audit
title: "컴플라이언스 감사용 문서 정리"
owner_agent: risk-compliance-agent
surface: cowork
phase: 1
primary_skill: document-review
secondary_skills: []
quality_gates: ["red-team-reviewer", "source-verifier"]
connectors: []
tags: ["compliance", "audit-prep", "document-organization", "file-management"]
estimated_minutes: 14
level: 입문
source: https://academy.claude.com/ja/use-cases/prep-scattered-documents-for-a-compliance-audit
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 컴플라이언스 감사용 문서 정리

> 흩어진 정책·계약·기록을 규제 심사용으로 정리하고 이름을 붙인다.

**이 조직에서의 용도:** 감독기관 검사·내부감사 대비 자료 정리

| 항목 | 값 |
|---|---|
| 도입 단계 | 1단계 PoC |
| 담당 에이전트 | [`risk-compliance-agent`](../../agents/risk-compliance-agent.md) — 리스크·컴플라이언스 |
| 실행 환경 | Cowork |
| 주 스킬 | [`document-review`](../../skills/document-review/SKILL.md) — 문서 검토·감사 |
| 필요 연결 | 없음(대화·업로드 파일만) |
| 예상 소요 | 14분 · 입문 |
| 원문 | [Claude Academy](https://academy.claude.com/ja/use-cases/prep-scattered-documents-for-a-compliance-audit) |

## 실행 흐름

주 스킬 `document-review`의 표준 절차를 이 유스케이스에 맞춰 적용한다.

1. 기준을 체크리스트로 구조화한다
2. 대상 전수를 체크리스트로 판정한다(통과·이탈·판단 필요)
3. 이탈 항목마다 근거 조항과 수정안(레드라인)을 단다
4. 위험도 순으로 정렬해 사람이 판단할 항목만 위로 올린다

## 참조 양식

- [`contract-review-points.md`](../../skills/document-review/references/contract-review-points.md)
- [`regulatory-change-checklist.md`](../../skills/document-review/references/regulatory-change-checklist.md)

## 입력

- 검토 대상 문서·자산(폴더 단위 가능)
- 기준 문서(플레이북, 브랜드/디자인 가이드, 규정)
- 허용 범위(필수/권고)

## 산출물

- 판정표 + 레드라인/수정안 + 에스컬레이션 목록

## 품질 게이트

- [`red-team-reviewer`](../../agents/quality/red-team-reviewer.md) — 결론·가정·논리의 약점을 반대 입장에서 공격하고 반례를 제시한다.
- [`source-verifier`](../../agents/quality/source-verifier.md) — 숫자와 사실 주장을 원천과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다.

## 이 플레이북을 우리 조직에 맞출 때

- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)
- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가
- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의
