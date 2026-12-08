# Claude Academy 유스케이스 → 에이전트·스킬 레퍼런스 아키텍처

Claude Academy(일본어판)의 유스케이스 **156건**을 "부서 에이전트 + 재사용 스킬 + 유스케이스 플레이북" 3계층으로 다시 묶은 설계 레퍼런스입니다.
유스케이스 맵(제품·부서·태그 목록)을 **실제로 돌릴 수 있는 구조**로 바꾸는 방법을 보여주는 것이 목적입니다.

- 156개 유스케이스를 하나씩 스킬로 만들면 중복이 많고 관리가 안 됩니다.
- 실제로는 **13개 작업 패턴**(리서치 브리프, 문서 검토, 데이터 분석 …)이 반복됩니다.
- 그래서 패턴을 **코어 스킬**로, 부서를 **에이전트**로, 개별 유스케이스를 **플레이북(설정·레시피)**으로 분리했습니다.

## 한눈에 보기

```mermaid
flowchart TB
    U[사용자 요청] --> O[Orchestrator<br/>라우팅 · 품질 게이트 지휘]
    O -->|catalog/routing.json| D

    subgraph D[부서 에이전트 13개]
        direction LR
        S1[sales] --- S2[marketing] --- S3[finance] --- S4[legal] --- S5[people]
        S6[engineering] --- S7[product] --- S8[design] --- S9[research]
        S10[operations] --- S11[education] --- S12[workplace] --- S13[personal]
    end

    D -->|플레이북 읽기| P[플레이북 156개<br/>playbooks/&lt;agent&gt;/&lt;slug&gt;.md]
    P -->|primary_skill| K

    subgraph K[코어 스킬 13개]
        direction LR
        K1[research-brief] --- K2[document-review] --- K3[synthesis-themes] --- K4[data-analysis]
        K5[financial-modeling] --- K6[reconciliation] --- K7[document-drafting] --- K8[deck-and-report]
        K9[content-voice] --- K10[briefing-routine] --- K11[triage-respond] --- K12[browser-operations] --- K13[interactive-artifact]
    end

    K --> Q

    subgraph Q[품질 게이트]
        direction LR
        Q1[red-team-reviewer] --> Q2[source-verifier] --> Q3[editor] --> Q4[visualizer]
    end

    Q --> R[결과물]
    P -.->|surface| X[실행 환경: Claude 채팅 · Cowork · Claude Tag · Claude in Chrome]
```

| 계층 | 수 | 무엇을 담나 | 위치 |
|---|---:|---|---|
| 오케스트레이터 | 1 | 요청 → 부서·플레이북 라우팅, 품질 게이트 순서 | [`agents/orchestrator.md`](agents/orchestrator.md) |
| 부서 에이전트 | 13 | 부서별 책임 범위, 담당 플레이북, 자주 쓰는 연결 | [`agents/`](agents) |
| 코어 스킬 | 13 | 부서와 무관하게 반복되는 작업 절차 | [`skills/`](skills) |
| 플레이북 | 156 | 유스케이스별 설정: 담당·스킬·연결·실행 환경·품질 게이트 | [`playbooks/`](playbooks) |
| 품질 에이전트 | 4 | 레드팀 → 출처검증 → 편집 → 시각화 | [`agents/quality/`](agents/quality) |

## 코어 스킬 분포

| 코어 스킬 | 하는 일 | 유스케이스 수 |
|---|---|---:|
| [`document-drafting`](skills/document-drafting/SKILL.md) | 메모·PRD·설계 문서·정책 초안 | 25 |
| [`interactive-artifact`](skills/interactive-artifact/SKILL.md) | 시뮬레이터·도해·학습 도구·앱 | 21 |
| [`research-brief`](skills/research-brief/SKILL.md) | 흩어진 정보 → 1페이지 브리프 | 16 |
| [`document-review`](skills/document-review/SKILL.md) | 기준 대비 검토·레드라인·감사 | 15 |
| [`data-analysis`](skills/data-analysis/SKILL.md) | 데이터 분석과 차트 | 13 |
| [`synthesis-themes`](skills/synthesis-themes/SKILL.md) | 피드백·녹취·스레드에서 주제 추출 | 11 |
| [`deck-and-report`](skills/deck-and-report/SKILL.md) | 발표 자료·정기 리포트 | 10 |
| [`content-voice`](skills/content-voice/SKILL.md) | 브랜드·문체 고정 콘텐츠 | 9 |
| [`triage-respond`](skills/triage-respond/SKILL.md) | 채널 감시·분류·응답 | 8 |
| [`briefing-routine`](skills/briefing-routine/SKILL.md) | 정기 브리핑·루틴 | 8 |
| [`financial-modeling`](skills/financial-modeling/SKILL.md) | 모델·시나리오 | 7 |
| [`browser-operations`](skills/browser-operations/SKILL.md) | 웹 화면·로컬 파일 조작 | 7 |
| [`reconciliation`](skills/reconciliation/SKILL.md) | 대사·장부 추출 | 6 |

상위 4개 스킬이 전체의 약 절반(77/156, 49%)을 차지합니다. 도입 초기에는 이 4개부터 조직 템플릿을 붙이는 것이 효율적입니다.
부서별 교차표는 [`docs/matrix.md`](docs/matrix.md)를 보세요.

## 저장소 구조

```
.
├── .claude-plugin/plugin.json   # Claude Code 플러그인으로 바로 불러올 수 있는 매니페스트
├── agents/
│   ├── orchestrator.md          # 라우터
│   ├── <dept>-agent.md          # 부서 에이전트 13개
│   └── quality/                 # 품질 게이트 에이전트 4개
├── skills/<skill-id>/
│   ├── SKILL.md                 # 코어 스킬 13개 (절차·입력·산출물·사용 플레이북)
│   └── references/              # 조직 템플릿·체크리스트를 넣는 자리
├── playbooks/<agent>/<slug>.md  # 유스케이스 156개
├── catalog/
│   ├── use-cases.json / .csv    # 분류 결과 전체
│   └── routing.json             # 오케스트레이터용 라우팅 표
├── data/academy-use-cases.raw.json  # 원천 데이터 (유스케이스 맵 대시보드와 동일)
├── industries/<id>/             # 산업군 프리셋 (부서 구성·선정 유스케이스·가드레일·양식)
│   ├── preset.json
│   └── references/<skill>/      # 해당 산업용 양식 → 생성 시 스킬 references/ 로 복사
├── dist/<id>/                   # 프리셋으로 만든 고객 전달본 (README가 도입 로드맵)
├── docs/
│   ├── architecture.md          # 설계 결정과 근거
│   ├── matrix.md                # 스킬 × 부서 / 스킬 × 실행 환경 교차표
│   └── extending.md             # 유스케이스 추가·조직 맞춤 방법
└── scripts/
    ├── taxonomy.py              # 분류 체계 (여기만 고치면 됨)
    ├── build.py                 # 생성기
    └── validate.py              # 구조·링크 검증
```

## 다시 만들기 · 검증

```bash
python3 scripts/build.py                  # 기본 레퍼런스(156건) 재생성
python3 scripts/build.py --preset finance # 산업 프리셋 → dist/finance/ 생성
python3 scripts/build.py --all            # 기본 + 모든 프리셋
python3 scripts/validate.py               # 기본 레퍼런스 검사 (프론트매터, 상대 링크, 참조 무결성)
python3 scripts/validate.py dist/finance  # 프리셋 결과물 검사
```

`agents/`, `skills/`, `playbooks/`, `catalog/`, `docs/matrix.md`, `dist/`는 생성물입니다. 직접 고치지 말고 [`scripts/taxonomy.py`](scripts/taxonomy.py)나 `industries/<id>/preset.json`을 고친 뒤 다시 생성하세요.

## 산업군 프리셋

팔로우업 미팅에서 고객사 산업에 맞춘 도입 구성을 바로 보여주기 위한 장치입니다. 기본 레퍼런스는 그대로 두고, 프리셋 파일 하나로 **부서 재구성 · 유스케이스 선별 · 도입 단계 · 산업 규칙 · 산업 양식**을 덧씌워 `dist/<id>/`에 전달본을 만듭니다.

| 프리셋 | 기준 | 유스케이스 | 결과물 |
|---|---|---|---|
| `finance` | 자산운용사 (부서 8개, 1단계 PoC 11건 + 2단계 20건, 양식 8종) | 31 | [`dist/finance/`](dist/finance/README.md) |
| `manufacturing` | 중견 B2B 제조사 (부서 9개, 1단계 PoC 11건 + 2단계 22건, 양식 6종) | 33 | [`dist/manufacturing/`](dist/manufacturing/README.md) |

새 산업군(공공, 유통, 헬스케어 등)은 기존 프리셋 폴더를 복사해 만듭니다. 절차는 [`docs/extending.md`](docs/extending.md)에 있습니다.

## 구축 사례 레퍼런스

유스케이스 맵에서 생성한 구조와 별개로, 실제 구축 사례의 조직 구조를 손으로 정리한 레퍼런스입니다. 생성기(`scripts/build.py`)는 이 폴더를 건드리지 않습니다.

| 사례 | 내용 | 위치 |
|---|---|---|
| 혼자 운영하는 리서치 조직 | 사람(대표) · AI 부대표 · 개발 · 분석 · 검수로 역할을 나누고, 지침서 · 훅 · 원장 · 관문으로 「AI는 제안, 결정은 사람」을 강제하는 구조 (에이전트 5 · 스킬 8 · 훅 1) | [`cases/solo-research-org/`](cases/solo-research-org/README.md) |

## 사용 방법

1. **레퍼런스로 읽기** — 우리 조직의 AI 도입 설계를 할 때 "어느 업무가 어느 패턴인지"를 [`docs/matrix.md`](docs/matrix.md)와 플레이북에서 찾아 그대로 가져다 씁니다.
2. **Claude Code 플러그인으로 불러오기** — 이 저장소를 플러그인으로 설치하면 에이전트와 코어 스킬이 등록됩니다. 플레이북은 에이전트가 필요할 때 읽는 참조 문서입니다.
3. **고객 맞춤** — 산업군 프리셋을 고르고, 고객사 조직도에 맞게 프리셋의 부서 이름만 바꿔 다시 생성합니다. 고객에게는 `dist/<id>/` 폴더만 전달합니다. 자세한 절차는 [`docs/extending.md`](docs/extending.md).

## 출처와 범위

- 원천: [Claude Academy 유스케이스 목록(일본어판)](https://academy.claude.com/ja/all?kind=use-case), 2026-11-03 수집. 제목과 요약은 한국어로 옮긴 것이며, 각 플레이북에 원문 링크가 있습니다.
- 플레이북의 실행 흐름·입력·산출물은 Academy 원문을 옮긴 것이 아니라, 주 스킬의 표준 절차를 적용한 **설계 템플릿**입니다. 실제 단계는 원문을 확인해 조직에 맞게 보강하세요.
- 패턴 분류는 태그 기반 규칙 + 수동 보정입니다. 기준은 [`docs/architecture.md`](docs/architecture.md)에 있습니다.
