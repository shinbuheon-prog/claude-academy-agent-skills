<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->

# Claude 에이전트·스킬 도입 구성 — 금융(자산운용)

자산운용사(공모·사모 운용, 기관·리테일 영업)를 기준으로 부서와 1차 도입 유스케이스를 고른 프리셋. 증권·보험·은행은 이 프리셋을 복사해 부서와 유스케이스만 바꿔 쓴다.

유스케이스 **31건**, 부서 에이전트 **8개**, 코어 스킬 **11개**, 품질 게이트 4개.

## 전제

- 부서 구성은 일반적인 자산운용사 기준의 가정이다. 고객사 조직도를 받으면 departments 의 이름과 담당 범위를 바꾼다.
- Claude Enterprise(채팅·Cowork)를 기본 실행 환경으로 본다. Claude Tag·Claude in Chrome 유스케이스는 2단계로 미뤘다.
- 고객 데이터·운용 데이터는 고객사 커넥터(사내 DB, 문서 저장소)로만 연결한다고 가정한다.

## 산업 규칙

모든 에이전트에 우선 적용된다.

- 결과물은 내부 검토용 초안이다. 투자 판단·투자 권유·고객 안내 문구로 그대로 쓰지 않는다.
- 미공개 중요정보(MNPI)가 담긴 자료는 해당 업무 담당 에이전트만 다루고, 다른 부서 결과물에 옮기지 않는다.
- 고객 개인정보·계좌 정보는 요청 범위를 넘어 모으거나 결과물에 남기지 않는다.
- 수치·규정 인용은 원천과 대조(source-verifier)를 거친 뒤에만 보고서에 쓴다.
- 주문·매매·고객 대상 발송 같은 외부 실행은 하지 않는다. 초안까지만 만든다.

## 1단계 PoC — 효과를 빨리 보여줄 수 있고, 연결이 적게 필요한 유스케이스

11건 · 필요한 연결: 업무 커넥터(MCP)(5), 시장·재무 데이터 서비스(S&P Global 등)(1), 고객 관리 시스템(CRM)(1)

| 유스케이스 | 담당 | 주 스킬 | 실행 환경 | 이 조직에서의 용도 |
|---|---|---|---|---|
| [차이 설명하기](playbooks/finance-ops-agent/explain-a-variance.md) | 재무·경영지원 | [`data-analysis`](skills/data-analysis/SKILL.md) | Cowork | 예산 대비 실적·운용보수 수익 차이 설명 |
| [투자 메모 작성](playbooks/investment-agent/draft-investment-memos.md) | 운용 | [`document-drafting`](skills/document-drafting/SKILL.md) | Claude 채팅 | 운용역의 투자 검토 메모 초안. 결론·투자 판단은 운용역이 한다 |
| [실적 발표 후 재무 모델 업데이트](playbooks/investment-agent/update-your-financial-model-after-earnings.md) | 운용 | [`financial-modeling`](skills/financial-modeling/SKILL.md) | Cowork | 커버리지 종목 실적 발표 후 모델 갱신 |
| [계약서 레드라인](playbooks/legal-agent/contract-playbook-review.md) | 법무 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 판매사·위탁 계약을 사내 기준 대비 레드라인 |
| [AI 정책 만들기](playbooks/operations-agent/generate-an-ai-policy.md) | 운영·IT | [`document-drafting`](skills/document-drafting/SKILL.md) | Claude 채팅 | 도입 전제 조건 — 사내 AI 사용 기준 |
| [조사로 시장 규모 산정](playbooks/research-agent/size-a-market-using-your-research.md) | 리서치 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork | 산업 리포트 작성 전 시장 규모 산정 |
| [원데이터로 통계 검증](playbooks/research-agent/verify-statistics-from-raw-data.md) | 리서치 | [`data-analysis`](skills/data-analysis/SKILL.md) | Claude 채팅 | 외부 리포트·보도 수치를 원데이터로 재확인 |
| [컴플라이언스 감사용 문서 정리](playbooks/risk-compliance-agent/prep-scattered-documents-for-a-compliance-audit.md) | 리스크·컴플라이언스 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 감독기관 검사·내부감사 대비 자료 정리 |
| [규제와 컴플라이언스](playbooks/risk-compliance-agent/regulatory-analysis.md) | 리스크·컴플라이언스 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 금융 규제 변경이 사내 규정·프로세스에 미치는 영향 정리 |
| [아카운트 리서치](playbooks/sales-agent/account-research-brief.md) | 영업·마케팅 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork | 연기금·공제회·판매사 등 기관 고객 미팅 전 브리프 |
| [여러 도구를 묶은 일일 브리핑](playbooks/workplace-agent/build-a-daily-briefing-across-your-tools.md) | 공통 업무 | [`briefing-routine`](skills/briefing-routine/SKILL.md) | Cowork | 시장·사내 메일·일정 아침 브리핑 |

## 2단계 확대 — 사내 시스템 연결, 정기 실행(예약 작업), 채널 상주가 필요한 유스케이스

20건 · 필요한 연결: 업무 커넥터(MCP)(4), 로컬 폴더(2), 고객 관리 시스템(CRM)(2), Excel(1), 스프레드시트(1), 사내 운용·회계 DB(1), Google Drive(1), 캘린더(1)

| 유스케이스 | 담당 | 주 스킬 | 실행 환경 | 이 조직에서의 용도 |
|---|---|---|---|---|
| [분개 대사와 작성](playbooks/finance-ops-agent/recon-journal-entries.md) | 재무·경영지원 | [`reconciliation`](skills/reconciliation/SKILL.md) | Cowork |  |
| [계좌 간 거래 대사](playbooks/finance-ops-agent/reconcile-transactions-across-your-accounts.md) | 재무·경영지원 | [`reconciliation`](skills/reconciliation/SKILL.md) | Cowork |  |
| [차이 분석을 경영진 슬라이드로](playbooks/finance-ops-agent/variance-exec-slides.md) | 재무·경영지원 | [`deck-and-report`](skills/deck-and-report/SKILL.md) | Cowork |  |
| [재무 모델 구축](playbooks/investment-agent/build-financial-models.md) | 운용 | [`financial-modeling`](skills/financial-modeling/SKILL.md) | Claude 채팅 |  |
| [과학부터 재무제표까지 기업 평가](playbooks/investment-agent/evaluate-a-company-from-the-science-to-the-balance-sheet.md) | 운용 | [`research-brief`](skills/research-brief/SKILL.md) | Claude 채팅 | 바이오·테크 등 기술 이해가 필요한 종목 평가 |
| [예측과 시나리오 모델링](playbooks/investment-agent/forecast-scenarios.md) | 운용 | [`financial-modeling`](skills/financial-modeling/SKILL.md) | Cowork | 금리·환율·경기 시나리오별 포트폴리오 영향 |
| [M&A 실사](playbooks/legal-agent/data-room-diligence.md) | 법무 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 대체투자·사모 딜 실사 자료 검토 |
| [대량 NDA 분류](playbooks/legal-agent/nda-review.md) | 법무 | [`document-review`](skills/document-review/SKILL.md) | Cowork |  |
| [IT 헬프 채널 요청 응답](playbooks/operations-agent/answer-requests-in-the-it-help-channel.md) | 운영·IT | [`triage-respond`](skills/triage-respond/SKILL.md) | Claude Tag |  |
| [Cowork로 벤더 일괄 처리](playbooks/operations-agent/process-batches-of-vendors-with-cowork.md) | 운영·IT | [`browser-operations`](skills/browser-operations/SKILL.md) | Cowork |  |
| [즉석 데이터 질문 답변](playbooks/research-agent/answer-the-adhoc.md) | 리서치 | [`data-analysis`](skills/data-analysis/SKILL.md) | Cowork | 사내 데이터 웨어하우스 즉석 질의 |
| [경쟁 분석과 포지셔닝 갭](playbooks/research-agent/competitive-teardown.md) | 리서치 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork | 커버리지 기업의 경쟁 구도 분석 |
| [도구에서 인사이트를 모아 덱 만들기](playbooks/research-agent/source-insights-from-your-tools-to-build-a-deck.md) | 리서치 | [`deck-and-report`](skills/deck-and-report/SKILL.md) | Cowork | 하우스뷰·운용 전략 회의 자료 |
| [SOX·내부통제 문서화](playbooks/risk-compliance-agent/sox-controls-doc.md) | 리스크·컴플라이언스 | [`document-drafting`](skills/document-drafting/SKILL.md) | Cowork | 내부통제 절차 문서화 |
| [벤더 리스크 리뷰](playbooks/risk-compliance-agent/vendor-risk-review.md) | 리스크·컴플라이언스 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 외부 위탁·IT 업체 리스크 점검 |
| [상담 준비](playbooks/sales-agent/call-prep-sheet.md) | 영업·마케팅 | [`research-brief`](skills/research-brief/SKILL.md) | Cowork |  |
| [영업 제안 발표 자료 만들기](playbooks/sales-agent/create-a-sales-proposal-presentation.md) | 영업·마케팅 | [`deck-and-report`](skills/deck-and-report/SKILL.md) | Claude 채팅 | 기관 제안서(위탁운용·펀드 제안) |
| [갱신 리스크 감사](playbooks/sales-agent/renewal-risk-audit.md) | 영업·마케팅 | [`document-review`](skills/document-review/SKILL.md) | Cowork | 위탁 계약 갱신·자금 이탈 리스크 점검 |
| [스레드에서 의사결정 문서로](playbooks/workplace-agent/thread-to-decision.md) | 공통 업무 | [`synthesis-themes`](skills/synthesis-themes/SKILL.md) | Cowork | 투자위원회·운용회의 논의 → 결정 기록 |
| [다음 주 회의 미리 준비](playbooks/workplace-agent/week-ahead-prep.md) | 공통 업무 | [`briefing-routine`](skills/briefing-routine/SKILL.md) | Cowork |  |

## 산업 양식

스킬이 작업 전에 읽는 금융사용 양식입니다. 고객사 실제 양식을 받으면 이 파일을 바꿉니다.

| 스킬 | 양식 |
|---|---|
| `research-brief` | [institutional-client-brief.md](skills/research-brief/references/institutional-client-brief.md) |
| `document-review` | [contract-review-points.md](skills/document-review/references/contract-review-points.md) |
| `document-review` | [regulatory-change-checklist.md](skills/document-review/references/regulatory-change-checklist.md) |
| `data-analysis` | [variance-commentary.md](skills/data-analysis/references/variance-commentary.md) |
| `financial-modeling` | [earnings-update-checklist.md](skills/financial-modeling/references/earnings-update-checklist.md) |
| `document-drafting` | [ai-policy-outline.md](skills/document-drafting/references/ai-policy-outline.md) |
| `document-drafting` | [investment-memo-template.md](skills/document-drafting/references/investment-memo-template.md) |
| `briefing-routine` | [morning-brief-format.md](skills/briefing-routine/references/morning-brief-format.md) |

## 성공 지표

- 유스케이스별 작업 시간 (도입 전 → 후)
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

이 폴더는 [기본 레퍼런스 아키텍처](../../README.md)의 `industries/finance/preset.json`으로 생성했습니다. 고객사 맞춤은 그 파일을 복사해 고친 뒤 `python3 scripts/build.py --preset <id>`로 다시 만듭니다.
