---
name: browser-operations
description: "API가 없는 웹 화면이나 로컬 파일을 직접 조작해 반복 작업을 처리한다. 예: Cowork로 벤더 일괄 처리."
---
<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# 브라우저·파일 조작 (`browser-operations`)

API가 없는 웹 화면이나 로컬 파일을 직접 조작해 반복 작업을 처리한다.

유스케이스 **1건**의 주 스킬. 부서 분포: 구매·SCM 1.

## 입력

- 대상 사이트·폴더
- 작업 규칙(분류 기준, 입력 값)
- 승인이 필요한 단계

## 절차

1. 작업 대상을 목록화하고 사전 확인을 받는다
2. 되돌릴 수 있는 동작부터 처리한다
3. 제출·삭제·결제 등은 사용자 승인 후 실행한다
4. 처리 로그를 남긴다

## 산출물

- 처리 결과 로그 + 정리된 파일/레코드

## 품질 게이트

- 별도 게이트 없음. 외부 게시·변경 동작은 사용자 승인 후 실행

## 확장 지점

- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)
- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계

## 이 스킬을 쓰는 플레이북

| 유스케이스 | 담당 에이전트 | 실행 환경 | 단계 |
|---|---|---|---|
| [Cowork로 벤더 일괄 처리](../../playbooks/procurement-scm-agent/process-batches-of-vendors-with-cowork.md) | `procurement-scm-agent` | Cowork | 2단계 확대 |
