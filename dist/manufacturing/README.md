<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# Claude 에이전트·스킬 도입 구성 — 제조(B2B 부품·장비)

부품·소재·장비를 만들어 기업 고객에 납품하는 중견 제조사를 기준으로 부서와 1차 도입 유스케이스를 고른 프리셋. 소비재·공정산업(화학·식품)은 이 프리셋을 복사해 부서와 유스케이스만 바꿔 쓴다.

유스케이스 **33건**, 부서 에이전트 **9개**, 코어 스킬 **11개**, 품질 게이트 4개.

## 전제

- 부서 구성은 일반적인 중견 제조사 기준의 가정이다. 고객사 조직도를 받으면 departments 의 이름과 담당 범위를 바꾼다.
- Claude Enterprise(채팅·Cowork)는 사무 업무용으로 쓰고, 설비·생산 시스템은 읽기 전용 데이터 연결만 한다고 가정한다.
- 생산·품질 데이터(MES·품질 시스템·데이터 웨어하우스) 연결은 2단계로 본다. 1단계는 사용자가 올린 파일과 문서로 시작한다.

## 산업 규칙

모든 에이전트에 우선 적용된다.

- 도면, 공정 조건(레시피), 원가·단가 등 핵심 기술·영업 자료는 해당 업무 담당 에이전트만 다루고, 다른 부서 결과물이나 외부로 옮기지 않는다.
- 설비·생산 시스템은 읽기만 한다. 설정 변경, 작업 지시, 발주 같은 실행은 하지 않는다.
- 안전·품질 판정(출하 승인, 불량 처리, 안전 조치)은 사람이 한다. 에이전트는 근거와 초안만 만든다.
- 수치·규격·규제 인용은 원천과 대조(source-verifier)를 거친 뒤에만 보고서에 쓴다.
- 공급사·고객사에 보내는 메일과 문서는 초안까지만 만들고, 발송은 담당자가 한다.

## 1단계 PoC — 업로드 파일·문서 중심으로 바로 시작할 수 있는 유스케이스

11건 · 필요한 연결: 업무 커넥터(MCP)(3), Slack(1), 영업 관리 시스템(CRM)(1)

| 유스케이스 | 담당 | 주 스킬 | 실행 환경 | 이 조직에서의 용도 |
|---|---|---|---|---|
| [차이 설명하기](playbooks/finance-agent/explain-a-variance.md) | 재무·원가 | [`data-analysis`](skills/data-analysis/SKILL.md) | Cowork | 표준원가 대비 실제원가 차이 설명 |
| [계약서 레드라인](playbooks/legal-compliance-agent/contract-playbook-review.md) | 법무·컴플라이언스 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 공급·납품 계약을 사내 기준 대비 레드라인 |
| [AI 정책 만들기](playbooks/operations-agent/generate-an-ai-policy.md) | 운영·IT | [`document-drafting`](skills/document-drafting/SKILL.md) | Claude 채팅 | 도입 전제 조건 — 기술자료 보호를 포함한 사내 AI 사용 기준 |
| [신규 입사자 온보딩 가이드](playbooks/people-agent/create-new-hire-onboarding-guides.md) | 인사 | [`document-drafting`](skills/document-drafting/SKILL.md) | Claude 채팅 | 현장·사무 신규 입사자 안내서 |
| [선택지 비교·분석](playbooks/procurement-scm-agent/compare-and-analyze-competing-options.md) | 구매·SCM | [`research-brief`](skills/research-brief/SKILL.md) | Claude 채팅 | 공급사 견적 비교표(단가·리드타임·품질·조건) |
| [벤더 협상 준비](playbooks/procurement-scm-agent/vendor-negotiation.md) | 구매·SCM | [`research-brief`](skills/research-brief/SKILL.md) | Cowork | 단가·계약 조건 협상 준비 |
| [사용자 피드백 패턴 분석](playbooks/production-quality-agent/analyze-patterns-in-user-feedback.md) | 생산·품질 | [`synthesis-themes`](skills/synthesis-themes/SKILL.md) | Claude 채팅 | 고객 클레임·불량 접수 내역에서 반복 유형 찾기 |
| [프로세스 플로차트 만들기](playbooks/production-quality-agent/create-a-process-flowchart.md) | 생산·품질 | [`interactive-artifact`](skills/interactive-artifact/SKILL.md) | Claude 채팅 | 공정·검사 절차 흐름도 (작업표준서 보조) |
| [장애 포스트모템 작성](playbooks/production-quality-agent/incident-postmortem.md) | 생산·품질 | [`document-drafting`](skills/document-drafting/SKILL.md) | Cowork | 품질 이슈·라인 정지 원인분석 보고서(8D 형식) 초안 |
| [컴플라이언스 감사용 문서 정리](playbooks/production-quality-agent/prep-scattered-documents-for-a-compliance-audit.md) | 생산·품질 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 품질·환경·안전 인증 심사 대비 문서 정리 |
| [아카운트 리서치](playbooks/sales-agent/account-research-brief.md) | 영업·마케팅 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork | 고객사(완성품 업체) 미팅 전 브리프 |

## 2단계 확대 — 생산·품질·영업 시스템 연결, 정기 실행, 채널 상주가 필요한 유스케이스

22건 · 필요한 연결: 업무 커넥터(MCP)(7), 영업 관리 시스템(CRM)(2), 이슈 트래커(1), 스프레드시트(1), 로컬 폴더(1), Google Drive(1), Excel(1)

| 유스케이스 | 담당 | 주 스킬 | 실행 환경 | 이 조직에서의 용도 |
|---|---|---|---|---|
| [차이 분석을 경영진 슬라이드로](playbooks/finance-agent/variance-exec-slides.md) | 재무·원가 | [`deck-and-report`](skills/deck-and-report/SKILL.md) | Cowork |  |
| [대량 NDA 분류](playbooks/legal-compliance-agent/nda-review.md) | 법무·컴플라이언스 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 공동개발·견적 단계 NDA 대량 분류 |
| [규제와 컴플라이언스](playbooks/legal-compliance-agent/regulatory-analysis.md) | 법무·컴플라이언스 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 환경·안전·수출 규제 변경 영향 |
| [IT 헬프 채널 요청 응답](playbooks/operations-agent/answer-requests-in-the-it-help-channel.md) | 운영·IT | [`triage-respond`](skills/triage-respond/SKILL.md) | Claude Tag |  |
| [통화 녹취로 회의록과 할 일 만들기](playbooks/operations-agent/meeting-notes-and-filed-tasks-from-a-call-transcript.md) | 운영·IT | [`triage-respond`](skills/triage-respond/SKILL.md) | Claude Tag | 생산·품질 회의록과 할 일 등록 |
| [예측과 시나리오 모델링](playbooks/procurement-scm-agent/forecast-scenarios.md) | 구매·SCM | [`financial-modeling`](skills/financial-modeling/SKILL.md) | Cowork | 수요·원자재 가격·환율 시나리오 |
| [Cowork로 벤더 일괄 처리](playbooks/procurement-scm-agent/process-batches-of-vendors-with-cowork.md) | 구매·SCM | [`browser-operations`](skills/browser-operations/SKILL.md) | Cowork | 공급사 등록·정보 갱신 일괄 처리 |
| [벤더 리스크 리뷰](playbooks/procurement-scm-agent/vendor-risk-review.md) | 구매·SCM | [`document-review`](skills/document-review/SKILL.md) | Cowork | 주요 공급사 리스크 점검(단일 공급원, 재무, 품질 이력) |
| [결론 전에 데이터 차트로 보기](playbooks/production-quality-agent/chart-your-data-before-you-commit.md) | 생산·품질 | [`data-analysis`](skills/data-analysis/SKILL.md) | Claude 채팅 | 공정·검사 데이터를 차트로 먼저 확인 |
| [워크플로 개선 플래너](playbooks/production-quality-agent/workflow-improvement-planner.md) | 생산·품질 | [`interactive-artifact`](skills/interactive-artifact/SKILL.md) | Claude 채팅 | 현장 개선 과제 기획 |
| [경쟁 분석과 포지셔닝 갭](playbooks/rnd-agent/competitive-teardown.md) | 연구개발 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork | 경쟁 제품 사양·포지셔닝 비교 |
| [설계 문서·RFC 작성](playbooks/rnd-agent/design-doc.md) | 연구개발 | [`document-drafting`](skills/document-drafting/SKILL.md) | Cowork | 설계 검토 문서 |
| [출시 준비 점검](playbooks/rnd-agent/launch-readiness.md) | 연구개발 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 신제품 양산 이관·출시 준비 점검 |
| [문제 정의서에서 PRD 작성](playbooks/rnd-agent/prd-from-a-one-pager.md) | 연구개발 | [`document-drafting`](skills/document-drafting/SKILL.md) | Cowork | 고객 요구사항 → 제품 사양서 |
| [원데이터로 통계 검증](playbooks/rnd-agent/verify-statistics-from-raw-data.md) | 연구개발 | [`data-analysis`](skills/data-analysis/SKILL.md) | Claude 채팅 | 시험·신뢰성 데이터 수치 재확인 |
| [배틀카드 라이브러리 구축](playbooks/sales-agent/build-a-battle-card-library.md) | 영업·마케팅 | [`research-brief`](skills/research-brief/SKILL.md) | Claude 채팅 | 경쟁사 대비 강점·대응 화법 |
| [상담 준비](playbooks/sales-agent/call-prep-sheet.md) | 영업·마케팅 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork |  |
| [영업 제안 발표 자료 만들기](playbooks/sales-agent/create-a-sales-proposal-presentation.md) | 영업·마케팅 | [`deck-and-report`](skills/deck-and-report/SKILL.md) | Claude 채팅 | 고객사 제안·견적 설명 자료 |
| [통화 기록 주제 추출](playbooks/sales-agent/transcript-themes.md) | 영업·마케팅 | [`synthesis-themes`](skills/synthesis-themes/SKILL.md) | Cowork | 고객 미팅 기록에서 요구사항·불만 추출 |
| [여러 도구를 묶은 일일 브리핑](playbooks/workplace-agent/build-a-daily-briefing-across-your-tools.md) | 공통 업무 | [`briefing-routine`](skills/briefing-routine/SKILL.md) | Cowork |  |
| [프로젝트 현황 보고서 생성](playbooks/workplace-agent/generate-project-status-reports.md) | 공통 업무 | [`deck-and-report`](skills/deck-and-report/SKILL.md) | Claude 채팅 | 개발·설비 투자 프로젝트 현황 보고 |
| [스레드에서 의사결정 문서로](playbooks/workplace-agent/thread-to-decision.md) | 공통 업무 | [`synthesis-themes`](skills/synthesis-themes/SKILL.md) | Cowork | 품질·개발 회의 논의 → 결정 기록 |

## 산업 양식

스킬이 작업 전에 읽는 금융사용 양식입니다. 고객사 실제 양식을 받으면 이 파일을 바꿉니다.

| 스킬 | 양식 |
|---|---|
| `research-brief` | [supplier-quote-comparison.md](skills/research-brief/references/supplier-quote-comparison.md) |
| `document-review` | [certification-audit-prep.md](skills/document-review/references/certification-audit-prep.md) |
| `synthesis-themes` | [customer-claim-analysis.md](skills/synthesis-themes/references/customer-claim-analysis.md) |
| `data-analysis` | [cost-variance-commentary.md](skills/data-analysis/references/cost-variance-commentary.md) |
| `document-drafting` | [ai-policy-outline.md](skills/document-drafting/references/ai-policy-outline.md) |
| `document-drafting` | [quality-issue-report-8d.md](skills/document-drafting/references/quality-issue-report-8d.md) |

## 성공 지표

- 품질 이슈 보고서 작성 시간 (도입 전 → 후)
- 견적 비교·협상 준비 시간
- 초안 채택률 (수정 없이 / 일부 수정 / 폐기)
- 출처검증 판정 중 '근거부족·반박됨' 비율
- 월간 활성 사용자와 부서별 사용 건수

## 구성 파일

- [`agents/orchestrator.md`](agents/orchestrator.md) — 라우터
- [`agents/`](agents) — 부서 에이전트와 품질 게이트
- [`skills/`](skills) — 코어 스킬과 산업 양식
- [`playbooks/`](playbooks) — 유스케이스별 실행 설정
- [`docs/matrix.md`](docs/matrix.md) — 스킬 × 부서 교차표
- [`catalog/use-cases.csv`](catalog/use-cases.csv) — 전체 목록 (엑셀로 열 수 있음)

이 폴더는 [기본 레퍼런스 아키텍처](../../README.md)의 `industries/manufacturing/preset.json`으로 생성했습니다. 고객사 맞춤은 그 파일을 복사해 고친 뒤 `python3 scripts/build.py --preset <id>`로 다시 만듭니다.
