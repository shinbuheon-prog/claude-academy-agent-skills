# 확장·조직 맞춤 가이드

## 1. 산업군 프리셋으로 고객 전달본 만들기 (팔로우업용)

```bash
python3 scripts/build.py --preset finance
python3 scripts/validate.py dist/finance
```

`dist/finance/` 폴더가 고객 전달본입니다. 그 안의 `README.md`가 도입 로드맵(전제 · 산업 규칙 · 1단계/2단계 유스케이스 · 산업 양식 · 성공 지표)입니다.

### 고객사 한 곳에 맞출 때

1. `industries/finance/`를 `industries/<고객 id>/`로 복사합니다 (예: `industries/kb-am/`).
2. `preset.json`에서 고칩니다.

| 필드 | 고칠 내용 |
|---|---|
| `id`, `name`, `description` | 고객사 이름과 범위 |
| `assumptions` | 미팅에서 확인한 사실로 교체 (확인 안 된 것은 가정으로 남김) |
| `departments` | 고객사 실제 부서명·담당 범위. 키(에이전트 id)는 영문 소문자-하이픈 |
| `use_cases` | 넣고 뺄 유스케이스, 담당 에이전트, `phase`(1/2), `note`(이 조직에서의 용도) |
| `connectors` | 커넥터 표시 이름을 고객사 시스템 이름으로 (예: "고객 관리 시스템(CRM)" → "○○ CRM") |
| `guardrails` | 고객사 정보보호·컴플라이언스 요구 |
| `success_metrics` | PoC 성공 기준 |

3. 고객사 실제 양식(보고서·체크리스트)을 받으면 `references/<skill>/`의 파일을 교체합니다.
4. `python3 scripts/build.py --preset <고객 id>` → `dist/<고객 id>/`를 고객에게 전달합니다.

> 고객사 전용 프리셋에 고객 내부 정보가 들어가면 이 레퍼런스 저장소에 올리지 말고, 비공개 저장소나 파일로 따로 관리·전달하세요.

### 새 산업군 프리셋 (제조, 공공, 유통 등)

1. `industries/finance/`를 복사해 `industries/<산업 id>/`를 만듭니다.
2. 그 산업의 일반적인 부서 구성으로 `departments`를 바꿉니다.
3. `catalog/use-cases.csv`(기본 156건)를 보며 해당 산업 유스케이스를 골라 `use_cases`를 채웁니다. 1단계는 10~12건 안쪽을 권장합니다.
4. 산업 양식을 `references/<skill>/`에 넣습니다. 양식이 없는 스킬은 기본 절차만으로 동작합니다.
5. `python3 scripts/build.py --all` 후 `validate.py dist/<산업 id>`.

## 2. 기본 레퍼런스에 유스케이스 추가

1. `data/academy-use-cases.raw.json`에 항목을 추가합니다. 필수 필드: `slug`, `url`, `title`, `summary`, `product`, `products`, `dept`, `depts`, `keywords`, `minutes`, `level`.
2. `python3 scripts/build.py --all` 실행.
3. "분류 실패"가 나오면 `scripts/taxonomy.py`의 `OVERRIDES`에 `slug: 코어 스킬 id`를 추가하고 다시 실행합니다.
4. `python3 scripts/validate.py`로 링크·참조를 확인합니다.

## 3. 코어 스킬 추가

새 패턴이 3건 이상 반복될 때만 추가합니다. 1~2건이면 기존 스킬 + 플레이북 설정으로 충분합니다.

1. `taxonomy.CORE_SKILLS`에 항목 추가 (이름, 설명, 입력, 절차, 산출물, 품질 게이트).
2. `taxonomy.RULES`에 매칭 태그 추가 (우선순위 위치 주의).
3. `build.py`의 `ROUTING_SIGNALS`에 오케스트레이터 판별 신호를 추가.

## 참고

- 생성 시 `skills/<id>/references/`는 초기화되고, 프리셋의 `industries/<id>/references/<skill>/` 파일이 복사됩니다. 양식은 항상 `industries/` 쪽에서 관리하세요.
- 프리셋 결과물은 기본 레퍼런스와 같은 구조라서, 같은 Claude Code 플러그인 방식으로 불러올 수 있습니다 (`dist/<id>/.claude-plugin/plugin.json`).
