"""data/academy-use-cases.raw.json + scripts/taxonomy.py → 저장소 산출물 전체를 다시 만든다.

사용법:  python3 scripts/build.py
생성물:  catalog/, agents/, skills/, playbooks/, docs/matrix.md
손으로 쓰는 파일(README.md, docs/architecture.md 등)은 건드리지 않는다.
"""
import csv
import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from taxonomy import (CONNECTOR_HINTS, CORE_SKILLS, DEPARTMENTS, OVERRIDES,  # noqa: E402
                      QUALITY_AGENTS, RULES, SURFACES)

GENERATED_NOTE = "<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 를 고칠 것 -->"


def tags_of(uc):
    return [t.strip() for t in (uc.get("keywords") or "").split(",") if t.strip()]


def classify(uc):
    tags = set(tags_of(uc))
    matched = [pid for pid, kws, slugs in RULES
               if tags & set(kws) or any(s in uc["slug"] for s in slugs)]
    primary = OVERRIDES.get(uc["slug"]) or (matched[0] if matched else None)
    if primary is None:
        raise SystemExit(f"분류 실패: {uc['slug']} — taxonomy.OVERRIDES 에 추가할 것")
    if primary not in CORE_SKILLS:
        raise SystemExit(f"알 수 없는 패턴 {primary} ({uc['slug']})")
    secondary = [m for m in matched if m != primary][:2]
    return primary, secondary


def connectors_of(uc):
    out = []
    for t in tags_of(uc):
        hint = CONNECTOR_HINTS.get(t)
        if hint and hint not in out:
            out.append(hint)
    if uc["product"] == "Claude in Chrome" and "Claude in Chrome" not in out:
        out.append("Claude in Chrome")
    return out


def load():
    raw = json.loads((ROOT / "data/academy-use-cases.raw.json").read_text(encoding="utf-8"))
    rows = []
    for uc in raw:
        agent_id = DEPARTMENTS[uc["dept"]][0]
        surface_id = SURFACES[uc["product"]][0]
        primary, secondary = classify(uc)
        rows.append({
            "slug": uc["slug"], "title": uc["title"], "summary": uc["summary"],
            "dept": uc["dept"], "agent": agent_id, "surface": surface_id, "product": uc["product"],
            "products": uc["products"], "primary_skill": primary, "secondary_skills": secondary,
            "connectors": connectors_of(uc), "tags": tags_of(uc), "minutes": uc["minutes"],
            "level": uc["level"], "academy_url": uc["url"], "academy_updated": uc.get("updated"),
        })
    return sorted(rows, key=lambda r: (r["agent"], r["slug"]))


def reset(path):
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)


def yaml_list(items):
    return "[" + ", ".join(json.dumps(i, ensure_ascii=False) for i in items) + "]"


def agent_meta():
    """agent_id → (표시 이름, 담당 범위)"""
    meta = {}
    for _, (aid, name, scope) in DEPARTMENTS.items():
        if scope:
            meta[aid] = (name, scope)
    return meta


# ── catalog ────────────────────────────────────────────────────────
def write_catalog(rows):
    d = ROOT / "catalog"
    reset(d)
    (d / "use-cases.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (d / "use-cases.csv").open("w", newline="", encoding="utf-8-sig") as f:
        cols = ["slug", "title", "dept", "agent", "surface", "primary_skill", "secondary_skills",
                "connectors", "minutes", "level", "academy_url"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: (" | ".join(r[c]) if isinstance(r[c], list) else r[c]) for c in cols})
    # 오케스트레이터가 읽는 라우팅 표 (가벼운 버전)
    routing = {r["slug"]: {"agent": r["agent"], "skill": r["primary_skill"], "surface": r["surface"],
                           "playbook": f"playbooks/{r['agent']}/{r['slug']}.md"} for r in rows}
    (d / "routing.json").write_text(json.dumps(routing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ── playbooks ──────────────────────────────────────────────────────
def write_playbooks(rows):
    d = ROOT / "playbooks"
    reset(d)
    for r in rows:
        name, _, summary, inputs, steps, output, gates = (r["primary_skill"], *CORE_SKILLS[r["primary_skill"]])
        surface_name = SURFACES[r["product"]][1]
        lines = [
            "---",
            f"id: {r['slug']}",
            f"title: {json.dumps(r['title'], ensure_ascii=False)}",
            f"owner_agent: {r['agent']}",
            f"surface: {r['surface']}",
            f"primary_skill: {r['primary_skill']}",
            f"secondary_skills: {yaml_list(r['secondary_skills'])}",
            f"quality_gates: {yaml_list(gates)}",
            f"connectors: {yaml_list(r['connectors'])}",
            f"tags: {yaml_list(r['tags'])}",
            f"estimated_minutes: {r['minutes']}",
            f"level: {r['level']}",
            f"source: {r['academy_url']}",
            "---",
            GENERATED_NOTE,
            "",
            f"# {r['title']}",
            "",
            f"> {r['summary']}",
            "",
            "| 항목 | 값 |",
            "|---|---|",
            f"| 담당 에이전트 | [`{r['agent']}`](../../agents/{r['agent']}.md) |",
            f"| 실행 환경 | {surface_name} |",
            f"| 주 스킬 | [`{r['primary_skill']}`](../../skills/{r['primary_skill']}/SKILL.md) — {CORE_SKILLS[r['primary_skill']][0]} |",
        ]
        if r["secondary_skills"]:
            sec = ", ".join(f"[`{s}`](../../skills/{s}/SKILL.md)" for s in r["secondary_skills"])
            lines.append(f"| 보조 스킬 | {sec} |")
        lines += [
            f"| 필요 연결 | {', '.join(r['connectors']) or '없음(대화·업로드 파일만)'} |",
            f"| 예상 소요 | {r['minutes']}분 · {r['level']} |",
            f"| 원문 | [Claude Academy]({r['academy_url']}) |",
            "",
            "## 실행 흐름",
            "",
            f"주 스킬 `{r['primary_skill']}`의 표준 절차를 이 유스케이스에 맞춰 적용한다.",
            "",
        ]
        lines += [f"{i}. {s}" for i, s in enumerate(steps, 1)]
        lines += [
            "",
            "## 입력",
            "",
            *[f"- {x}" for x in inputs],
            "",
            "## 산출물",
            "",
            f"- {output}",
            "",
            "## 품질 게이트",
            "",
        ]
        if gates:
            lines += [f"- [`{g}`](../../agents/quality/{g}.md) — {QUALITY_AGENTS[g][1]}" for g in gates]
        else:
            lines.append("- 없음 — 결과가 바로 채널·DM에 게시되므로, 게시 전 사용자 확인 규칙을 에이전트 설정에 둔다.")
        lines += [
            "",
            "## 이 플레이북을 우리 조직에 맞출 때",
            "",
            "- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)",
            "- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가",
            "- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의",
            "",
        ]
        p = d / r["agent"] / f"{r['slug']}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines), encoding="utf-8")


# ── core skills ────────────────────────────────────────────────────
def write_skills(rows):
    d = ROOT / "skills"
    reset(d)
    by_skill = defaultdict(list)
    for r in rows:
        by_skill[r["primary_skill"]].append(r)
    for sid, (name, summary, inputs, steps, output, gates) in CORE_SKILLS.items():
        used = by_skill[sid]
        depts = Counter(agent_meta()[r["agent"]][0] for r in used)
        examples = ", ".join(r["title"] for r in used[:4])
        desc = f"{summary} 예: {examples}."
        lines = [
            "---",
            f"name: {sid}",
            f"description: {json.dumps(desc, ensure_ascii=False)}",
            "---",
            GENERATED_NOTE,
            "",
            f"# {name} (`{sid}`)",
            "",
            summary,
            "",
            f"Academy 유스케이스 **{len(used)}건**의 주 스킬. 부서 분포: "
            + ", ".join(f"{k} {v}" for k, v in depts.most_common()) + ".",
            "",
            "## 입력",
            "",
            *[f"- {x}" for x in inputs],
            "",
            "## 절차",
            "",
            *[f"{i}. {s}" for i, s in enumerate(steps, 1)],
            "",
            "## 산출물",
            "",
            f"- {output}",
            "",
            "## 품질 게이트",
            "",
        ]
        if gates:
            lines += [f"- `{g}` ({QUALITY_AGENTS[g][0]})" for g in gates]
        else:
            lines.append("- 별도 게이트 없음. 외부 게시·변경 동작은 사용자 승인 후 실행")
        lines += [
            "",
            "## 확장 지점",
            "",
            "- `references/` — 조직 템플릿, 체크리스트, 용어집을 넣는다 (스킬 본문은 짧게 유지)",
            "- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계는 코드로 둔다",
            "",
            "## 이 스킬을 쓰는 플레이북",
            "",
            "| 유스케이스 | 담당 에이전트 | 실행 환경 |",
            "|---|---|---|",
        ]
        for r in used:
            lines.append(f"| [{r['title']}](../../playbooks/{r['agent']}/{r['slug']}.md) | `{r['agent']}` | {SURFACES[r['product']][1]} |")
        lines.append("")
        p = d / sid / "SKILL.md"
        p.parent.mkdir(parents=True)
        p.write_text("\n".join(lines), encoding="utf-8")
        (d / sid / "references").mkdir()
        (d / sid / "references" / ".gitkeep").write_text("", encoding="utf-8")


# ── agents ─────────────────────────────────────────────────────────
def write_agents(rows):
    d = ROOT / "agents"
    reset(d)
    meta = agent_meta()
    by_agent = defaultdict(list)
    for r in rows:
        by_agent[r["agent"]].append(r)

    # 오케스트레이터
    o = [
        "---",
        "name: orchestrator",
        "description: \"업무 요청을 받아 담당 부서 에이전트와 플레이북을 고르고, 결과물에 품질 게이트를 건다. 어느 부서 일인지 불분명한 요청의 첫 진입점.\"",
        "tools: Read, Grep, Glob, Agent",
        "---",
        GENERATED_NOTE,
        "",
        "# Orchestrator",
        "",
        "## 역할",
        "",
        "1. 요청을 `catalog/routing.json`의 유스케이스와 대조한다 (제목·태그·의도).",
        "2. 맞는 유스케이스가 있으면 그 `agent`에게 플레이북 경로와 함께 위임한다.",
        "3. 맞는 것이 없으면 아래 '패턴 판별'로 주 스킬을 고르고, 가장 가까운 부서 에이전트에 위임한다.",
        "4. 부서 에이전트의 결과물에 플레이북의 `quality_gates` 순서대로 품질 에이전트를 실행한다.",
        "5. 실행 환경(`surface`)이 현재 세션과 다르면 사용자에게 어디서 돌리는 게 맞는지 알린다.",
        "",
        "## 패턴 판별 (매칭되는 유스케이스가 없을 때)",
        "",
        "| 요청 신호 | 주 스킬 |",
        "|---|---|",
    ]
    signals = {
        "research-brief": "조사해줘, 브리프, 상담 준비, 비교 검토",
        "document-review": "검토해줘, 레드라인, 감사, 가이드 위반 확인",
        "synthesis-themes": "피드백/녹취/설문 정리, 주제 뽑기",
        "data-analysis": "분석, 차트, 지표, 왜 변했나",
        "financial-modeling": "모델, 시나리오, 예측, 예산",
        "reconciliation": "대사, 맞춰보기, 장부 반영",
        "document-drafting": "초안, 메모, PRD, 정책, 가이드",
        "deck-and-report": "발표 자료, 보고서, 경영진 요약",
        "content-voice": "브랜드 톤, 내 문체, 채널별 변환",
        "briefing-routine": "매일/매주 정리, 아침 브리핑",
        "triage-respond": "채널 감시, 문의 응답, 알림 분류",
        "browser-operations": "사이트에서 처리, 파일 정리, 일괄 입력",
        "interactive-artifact": "시뮬레이터, 인터랙티브, 앱, 학습 도구",
    }
    for sid, (name, *_r) in CORE_SKILLS.items():
        o.append(f"| {signals[sid]} | [`{sid}`](../skills/{sid}/SKILL.md) {name} |")
    o += ["", "## 부서 에이전트", "", "| 에이전트 | 담당 | 플레이북 수 |", "|---|---|---|"]
    for aid in sorted(by_agent):
        name, scope = meta[aid]
        o.append(f"| [`{aid}`]({aid}.md) | {name} — {scope} | {len(by_agent[aid])} |")
    o += ["", "## 품질 에이전트", ""]
    o += [f"- [`{q}`](quality/{q}.md) — {n}: {desc}" for q, (n, desc) in QUALITY_AGENTS.items()]
    o.append("")
    (d / "orchestrator.md").write_text("\n".join(o), encoding="utf-8")

    # 부서 에이전트
    for aid, items in sorted(by_agent.items()):
        name, scope = meta[aid]
        skills = Counter(r["primary_skill"] for r in items)
        surfaces = Counter(SURFACES[r["product"]][1] for r in items)
        conns = Counter(c for r in items for c in r["connectors"])
        lines = [
            "---",
            f"name: {aid}",
            f"description: {json.dumps(f'{name} 업무 담당 에이전트. {scope}. 오케스트레이터가 위임한 요청을 플레이북에 따라 실행한다.', ensure_ascii=False)}",
            "tools: Read, Grep, Glob, Write, Edit, Bash, WebSearch, WebFetch",
            "---",
            GENERATED_NOTE,
            "",
            f"# {name} 에이전트 (`{aid}`)",
            "",
            f"담당: {scope}",
            "",
            "## 작업 방식",
            "",
            "1. 위임받은 플레이북(`playbooks/" + aid + "/<slug>.md`)을 읽는다.",
            "2. 플레이북의 `primary_skill` 스킬을 불러 표준 절차를 따른다. `secondary_skills`는 필요한 단계에서만 쓴다.",
            "3. `connectors`에 적힌 연결이 없으면 멈추고 무엇이 필요한지 보고한다 — 데이터를 지어내지 않는다.",
            "4. 결과물과 함께 사용한 출처 목록을 오케스트레이터에 돌려준다 (품질 게이트 입력).",
            "5. 메시지 발송·파일 삭제·외부 게시는 사용자 승인 없이 하지 않는다.",
            "",
            "## 프로필",
            "",
            "- 주로 쓰는 스킬: " + ", ".join(f"`{k}` {v}" for k, v in skills.most_common()),
            "- 실행 환경: " + ", ".join(f"{k} {v}" for k, v in surfaces.most_common()),
            "- 자주 필요한 연결: " + (", ".join(f"{k} {v}" for k, v in conns.most_common(6)) or "없음"),
            "",
            f"## 플레이북 ({len(items)}건)",
            "",
            "| 유스케이스 | 주 스킬 | 실행 환경 | 소요 |",
            "|---|---|---|---|",
        ]
        for r in items:
            lines.append(f"| [{r['title']}](../playbooks/{aid}/{r['slug']}.md) | `{r['primary_skill']}` | "
                         f"{SURFACES[r['product']][1]} | {r['minutes']}분 |")
        lines.append("")
        (d / f"{aid}.md").write_text("\n".join(lines), encoding="utf-8")

    # 품질 에이전트
    q = d / "quality"
    q.mkdir()
    checks = {
        "red-team-reviewer": ["결론을 뒤집을 수 있는 반례·누락 데이터를 찾는다", "가정이 바뀌면 결론이 어떻게 변하는지 1~2개 시나리오로 보인다",
                              "약점마다 '치명/보완/참고'로 등급을 매긴다"],
        "source-verifier": ["숫자·고유명사·인용을 검증 단위로 쪼갠다", "원천(문서·데이터·URL)과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다",
                            "근거부족·반박됨 항목은 수정안이나 삭제를 제안한다"],
        "editor": ["독자와 목적에 맞게 목차·논리 순서를 정리한다", "중복과 장황한 문장을 줄이고 용어를 통일한다", "레이아웃(제목 위계, 표, 여백)을 정돈한다"],
        "visualizer": ["슬라이드·섹션마다 핵심 메시지 1개를 확인한다", "메시지를 가장 잘 보이는 도식·차트 형태를 고른다", "숫자 표기·축·범례가 원천과 일치하는지 본다"],
    }
    for qid, (qname, qdesc) in QUALITY_AGENTS.items():
        users = [r for r in rows if qid in CORE_SKILLS[r["primary_skill"]][5]]
        body = [
            "---",
            f"name: {qid}",
            f"description: {json.dumps(f'{qname}. {qdesc}', ensure_ascii=False)}",
            "tools: Read, Grep, Glob, WebSearch, WebFetch",
            "---",
            GENERATED_NOTE,
            "",
            f"# {qname} (`{qid}`)",
            "",
            qdesc,
            "",
            "## 점검 항목",
            "",
            *[f"- {c}" for c in checks[qid]],
            "",
            "## 출력 형식",
            "",
            "| # | 위치 | 판정 | 근거 | 제안 |",
            "|---|---|---|---|---|",
            "",
            "## 적용 범위",
            "",
            f"이 게이트를 거치는 플레이북: **{len(users)}건** (주 스킬 기준 — "
            + ", ".join(f"`{s}`" for s, v in CORE_SKILLS.items() if qid in v[5]) + ")",
            "",
            "## 파이프라인 순서",
            "",
            "`red-team-reviewer` → `source-verifier` → `editor` → `visualizer` — 플레이북에 있는 게이트만 이 순서로 실행한다.",
            "",
        ]
        (q / f"{qid}.md").write_text("\n".join(body), encoding="utf-8")


# ── matrix ─────────────────────────────────────────────────────────
def write_matrix(rows):
    meta = agent_meta()
    agents = sorted({r["agent"] for r in rows})
    grid = Counter((r["primary_skill"], r["agent"]) for r in rows)
    surf = Counter((r["primary_skill"], r["surface"]) for r in rows)
    lines = [GENERATED_NOTE, "", "# 스킬 × 에이전트 매트릭스", "",
             f"유스케이스 {len(rows)}건을 주 스킬(행)과 담당 에이전트(열)로 교차 집계했다.", "",
             "| 주 스킬 | " + " | ".join(meta[a][0] for a in agents) + " | 합계 |",
             "|---|" + "---:|" * (len(agents) + 1)]
    for sid, (name, *_r) in CORE_SKILLS.items():
        cells = [str(grid[(sid, a)] or "") for a in agents]
        lines.append(f"| `{sid}` {name} | " + " | ".join(cells) + f" | **{sum(grid[(sid, a)] for a in agents)}** |")
    totals = [str(sum(1 for r in rows if r["agent"] == a)) for a in agents]
    lines.append("| **합계** | " + " | ".join(totals) + f" | **{len(rows)}** |")
    sids = [s[0] for s in SURFACES.values()]
    lines += ["", "## 스킬 × 실행 환경", "", "| 주 스킬 | " + " | ".join(v[1] for v in SURFACES.values()) + " |",
              "|---|" + "---:|" * len(sids)]
    for sid, (name, *_r) in CORE_SKILLS.items():
        lines.append(f"| `{sid}` | " + " | ".join(str(surf[(sid, s)] or "") for s in sids) + " |")
    lines.append("")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs/matrix.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    rows = load()
    write_catalog(rows)
    write_playbooks(rows)
    write_skills(rows)
    write_agents(rows)
    write_matrix(rows)
    c = Counter(r["primary_skill"] for r in rows)
    print(f"유스케이스 {len(rows)}건 → 에이전트 {len({r['agent'] for r in rows})}개, 코어 스킬 {len(CORE_SKILLS)}개")
    for k, v in c.most_common():
        print(f"  {k:22s} {v}")


if __name__ == "__main__":
    main()
