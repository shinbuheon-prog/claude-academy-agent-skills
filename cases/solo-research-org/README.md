# 혼자 운영하는 리서치 조직 — 에이전트·스킬 설계 레퍼런스

한 사람이 관심종목 리서치를 **"개인 자산운용사"처럼** 운영하기 위해 Claude로 짠 조직 구조를, 다른 사람이 가져다 쓸 수 있게 에이전트·스킬·훅·원장 단위로 정리한 설계 레퍼런스입니다.

> **한 문장:** AI는 제안하고, 사람이 결정하고, 기계가 같은 규칙을 반복한다.

- 근거 사례: 개인 AI투자시스템 구축 사례(2026-04 ~ 2026-11, 발표 자료 「혼자 운영하는 리서치 조직, Claude로 만들기」).
- 이 폴더는 그 사례의 **구조를 일반화한 템플릿**입니다. 실제 운영 저장소의 코드·데이터·보유 정보는 들어 있지 않습니다.
- 투자 자문이 아닙니다. 이 구조는 매매 지시·실거래·자동 주문을 **하지 않는 것**을 전제로 합니다.

## 한눈에 보기

```mermaid
flowchart TB
    subgraph H[사람 · 대표]
        D[결정함<br/>승인 · 기각 · 보류 · 확신도]
    end

    subgraph M[기계 · 실무팀 — LLM 없음]
        A1[예약 작업<br/>수집 · 계산 · 검사 · 배포]
    end

    subgraph C[Claude · 제안하는 곳]
        VP[vice-president<br/>운영 점검 · 주간 보고]
        DEV[developer<br/>지시문 → PR]
        AN[analyst<br/>원문만으로 초안]
        VC[value-checker<br/>단위 · 통화 대조]
        RB[rebuttal-checker<br/>숫자를 원문과 대조]
    end

    SRC[데이터 원천] --> A1 --> REPO[(저장소 = 유일한 원본<br/>모든 산출물에 기준일)]
    REPO --> WEB[대시보드 · 보는 곳]
    REPO --> SHEET[시트 · 정하는 곳]
    SHEET --> D
    D -->|결정 기록| REPO
    REPO --> C
    C -.->|제안 파일 · PR| REPO
    AN --> VC --> RB
    HOOK{{훅 · 원장 게이트}} -.->|사람 소유 파일 쓰기 차단| C
```

점선은 **제안**입니다. Claude 쪽에서 저장소로 들어가는 길은 제안 파일과 PR뿐이고, 머지와 결정은 사람이 합니다.

## 조직도 — 역할과 「하지 않는 일」

| 역할 | 실체 | 하는 일 | 하지 않는 일 | 정의 |
|---|---|---|---|---|
| 대표 | 사람 | 대상 지정 · 결정 · 결정함 승인 · PR 머지 | 수집 · 계산 · 점검 | [`docs/roles.md`](docs/roles.md) |
| AI 부대표 | 예약 작업(Cowork) | 평일 운영 점검 · 주간 보고 · 개선 요청 | 매매 지시 · 보유 열람 | [`agents/vice-president.md`](agents/vice-president.md) |
| 실무팀 | 예약 워크플로 · 시트 스크립트 | 수집 · 파이프라인 · 알림 · 배포 | 해석 · 판단 | [`docs/operating-rhythm.md`](docs/operating-rhythm.md) |
| 개발팀 | Claude Code | 지시문을 받아 코드 개선 → PR | 머지 | [`agents/developer.md`](agents/developer.md) |
| 분석 | 서브에이전트 | 원문만으로 초안 | 원문 없는 숫자 | [`agents/analyst.md`](agents/analyst.md) |
| 검수 | 서브에이전트 · 다른 AI 리뷰어 | 단위·통화 대조, 숫자 원문 대조, 코드 리뷰 | 결정 | [`agents/value-checker.md`](agents/value-checker.md) · [`agents/rebuttal-checker.md`](agents/rebuttal-checker.md) |

역할을 나눌 때 「하는 일」보다 **「하지 않는 일」 칸을 먼저 채웁니다.** 권한 경계가 거기서 정해집니다.

## 구성 요소

| 장치 | 무엇 | 위치 |
|---|---|---|
| 지침서 | 세션마다 읽는 규칙. 사고에서 나온 절대 규칙 | [`CLAUDE.md`](CLAUDE.md) |
| 훅 | 규칙을 문장이 아니라 실행으로 강제. 사람 소유 파일 쓰기 차단 | [`hooks/`](hooks) |
| 서브에이전트 | 분석 · 밸류 검사 · 반박(원문 대조) + 부대표 · 개발 | [`agents/`](agents) |
| 스킬 | 반복 절차를 명령으로 | [`skills/`](skills) |
| 원장 | 자산마다 의미 · 소유자 · 민감도 · 재현 가능 여부 | [`ledger/`](ledger) |
| 관문 | 완료의 정의를 숫자로. 미측정은 통과가 아님 | [`docs/gates.md`](docs/gates.md) |

### 스킬 목록

| 스킬 | 언제 | 누가 쓰나 | 출처 |
|---|---|---|---|
| [`earnings-brief`](skills/earnings-brief/SKILL.md) | 실적 발표 D-7 / D-3 | analyst | 사례 |
| [`deep-analysis`](skills/deep-analysis/SKILL.md) | 후보가 우선순위 큐에 올랐을 때 | analyst → value-checker → rebuttal-checker | 사례 |
| [`source-check`](skills/source-check/SKILL.md) | 숫자·주장을 내보내기 전, 복원 작업 뒤 | rebuttal-checker · developer | 사례 |
| [`ledger-commit`](skills/ledger-commit/SKILL.md) | 커밋 직전 | developer | 사례 |
| [`ops-check`](skills/ops-check/SKILL.md) | 평일 오전(예약) | vice-president | 사례의 운영 절차를 스킬로 정리 |
| [`weekly-report`](skills/weekly-report/SKILL.md) | 월요일 오전(예약) | vice-president | 사례의 운영 절차를 스킬로 정리 |
| [`incident-to-rule`](skills/incident-to-rule/SKILL.md) | 사고·실수 직후 | developer · 대표 | 사례의 원칙을 스킬로 정리 |
| [`preregister-experiment`](skills/preregister-experiment/SKILL.md) | 백테스트·실험 전 | analyst · 대표 | 사례의 원칙을 스킬로 정리 |

「사례」는 원 사례에 같은 이름의 장치가 있던 것, 「스킬로 정리」는 사례에서 사람이나 예약 작업이 하던 절차를 이 레퍼런스에서 스킬 형태로 옮긴 것입니다.

## 운영 루프

```mermaid
flowchart LR
    L1[1 수집<br/>기준일 부착] --> L2[2 라벨<br/>의미 · 소유자 · 민감도] --> L3[3 판정<br/>같은 규칙으로]
    L3 --> L4[4 결정<br/>사람만] --> L5[5 기록<br/>확신도 · 예상 · AI 의견은 따로] --> L6[6 개정<br/>사고 · 적중률 → 규칙]
    L6 --> L1
```

1~3은 기계가 같은 규칙으로 반복하고, 4는 사람만 합니다. 5가 쌓여야 6에서 규칙과 지침서를 고칠 근거가 생깁니다. 자세한 구조는 [`docs/architecture.md`](docs/architecture.md).

## 운영 원칙 6가지

1. **AI는 제안자로** — 제안 → 승인 → 반영, 한 방향.
2. **사람의 판단은 별도 자산** — 점수·결정은 다시 만들 수 없다. 보호와 백업이 먼저.
3. **규칙은 파일 한 곳에** — 임계값을 코드와 문서 두 곳에 적지 않는다.
4. **지침서는 사고 기록으로** — 같은 실수를 AI가 반복하지 않게 한 줄씩.
5. **검증은 구조로** — 테스트 · CI · 교차 리뷰 · 미측정은 통과가 아니다.
6. **실험은 결과 전에 적는다** — 사전등록과 시도 횟수 기록.

## 폴더 구조

```
cases/solo-research-org/
├── .claude-plugin/plugin.json   # Claude Code 플러그인 매니페스트
├── CLAUDE.md                    # 지침서 템플릿 (절대 규칙 + 사고→규칙 표)
├── agents/                      # 부대표 · 개발 · 분석 · 밸류 검사 · 반박
├── skills/<id>/SKILL.md         # 반복 절차 8개
├── hooks/
│   ├── hooks.json               # PreToolUse 등록
│   └── protect_human_owned.py   # 사람 소유 파일 쓰기 차단
├── ledger/assets.example.json   # 자산 원장 예시
└── docs/
    ├── architecture.md          # 3층 구조 · 데이터 5층 · 거버넌스
    ├── roles.md                 # 역할 분담과 권한 경계
    ├── operating-rhythm.md      # 하루 · 한 주 리듬
    ├── gates.md                 # 완료의 정의(관문 지표)
    └── adapting.md              # 내 조직 · 다른 도메인에 옮기기
```

## 쓰는 방법

1. **읽는 순서** — 이 README → [`docs/roles.md`](docs/roles.md) → [`CLAUDE.md`](CLAUDE.md) → [`docs/architecture.md`](docs/architecture.md).
2. **내 저장소에 옮기기** — `CLAUDE.md`, `agents/`, `skills/`, `hooks/`, `ledger/`를 복사하고 [`docs/adapting.md`](docs/adapting.md)의 순서대로 고칩니다. 가장 먼저 채울 것은 원장의 **사람 소유 파일 목록**입니다.
3. **플러그인으로 불러오기** — 이 폴더를 Claude Code 플러그인으로 설치하면 에이전트 · 스킬 · 훅이 등록됩니다.

## 범위와 한계

- 발표 자료에 공개된 구조만 옮겼습니다. 실제 운영 저장소의 파일 이름·임계값·종목·보유 정보는 싣지 않았습니다.
- 에이전트·스킬 본문은 사례의 역할과 원칙을 바탕으로 쓴 **설계 템플릿**이며, 원 시스템의 파일을 복사한 것이 아닙니다.
- 훅 스크립트는 예시 원장으로 동작을 확인했지만, 실제 저장소에서는 경로 규칙을 맞춘 뒤 다시 시험해야 합니다.
- 다른 AI 리뷰어(교차 리뷰)는 외부 도구라 에이전트 파일로 두지 않고 [`docs/roles.md`](docs/roles.md)에 절차로만 적었습니다.
