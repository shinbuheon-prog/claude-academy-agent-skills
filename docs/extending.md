# 확장·조직 맞춤 가이드

## 유스케이스 추가

1. `data/academy-use-cases.raw.json`에 항목을 추가합니다. 필수 필드: `slug`, `url`, `title`, `summary`, `product`, `products`, `dept`, `depts`, `keywords`, `minutes`, `level`.
2. `python3 scripts/build.py` 실행.
3. "분류 실패"가 나오면 `scripts/taxonomy.py`의 `OVERRIDES`에 `slug: 코어 스킬 id`를 추가하고 다시 실행합니다.
4. `python3 scripts/validate.py`로 링크·참조를 확인합니다.

## 코어 스킬 추가

새 패턴이 3건 이상 반복될 때만 추가합니다. 1~2건이면 기존 스킬 + 플레이북 설정으로 충분합니다.

1. `taxonomy.CORE_SKILLS`에 항목 추가 (이름, 설명, 입력, 절차, 산출물, 품질 게이트).
2. `taxonomy.RULES`에 매칭 태그 추가 (우선순위 위치 주의).
3. `build.py`의 `write_agents` 안 `signals`에 오케스트레이터 판별 신호를 추가.

## 고객사 맞춤 (리셀·컨설팅용)

| 단계 | 할 일 | 수정 위치 |
|---|---|---|
| 1. 부서 매핑 | 고객사 조직도에 맞게 에이전트를 합치거나 나눔 | `taxonomy.DEPARTMENTS` |
| 2. 범위 축소 | 도입 1차에 쓸 유스케이스만 남김 | 원천 JSON |
| 3. 연결 확인 | 고객사 커넥터 이름으로 교체 | `taxonomy.CONNECTOR_HINTS` |
| 4. 템플릿 주입 | 보고서 양식·체크리스트·용어집 | `skills/<id>/references/` (생성 시 유지되도록 별도 보관 후 복사) |
| 5. 실행 환경 결정 | 채팅/Cowork/Tag/Chrome 중 계약 범위 | 플레이북 `surface` |

> `skills/<id>/references/`는 `build.py` 실행 시 초기화됩니다. 조직 자료는 `org/<id>/references/`처럼 별도 폴더에 두고 배포 전에 복사하는 방식을 권장합니다.
