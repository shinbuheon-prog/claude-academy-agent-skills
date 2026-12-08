"""원천 데이터 + 분류 체계(taxonomy.py) [+ 산업 프리셋] → 에이전트·스킬·플레이북 저장소를 만든다.

사용법
  python3 scripts/build.py                    # 기본 레퍼런스(156건)를 저장소 루트에 생성
  python3 scripts/build.py --preset finance   # 산업 프리셋 → dist/finance/ 에 고객 전달본 생성
  python3 scripts/build.py --all              # 기본 + industries/ 아래 모든 프리셋

생성물: catalog/, agents/, skills/, playbooks/, docs/matrix.md (+ 프리셋은 README.md, .claude-plugin/)
손으로 쓰는 파일(루트 README.md, docs/architecture.md 등)은 건드리지 않는다.
"""
import argparse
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

GENERATED_NOTE = "<!-- 자동 생성 파일: scripts/build.py 로 다시 만든다. 직접 고치지 말고 taxonomy.py 나 industries/ 프리셋을 고칠 것 -->"

ROUTING_SIGNALS = {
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

QUALITY_CHECKS = {
    "red-team-reviewer": ["결론을 뒤집을 수 있는 반례·누락 데이터를 찾는다", "가정이 바뀌면 결론이 어떻게 변하는지 1~2개 시나리오로 보인다",
                          "약점마다 '치명/보완/참고'로 등급을 매긴다"],
    "source-verifier": ["숫자·고유명사·인용을 검증 단위로 쪼갠다", "원천(문서·데이터·URL)과 대조해 확인/부분확인/근거부족/반박됨으로 판정한다",
                        "근거부족·반박됨 항목은 수정안이나 삭제를 제안한다"],
    "editor": ["독자와 목적에 맞게 목차·논리 순서를 정리한다", "중복과 장황한 문장을 줄이고 용어를 통일한다", "레이아웃(제목 위계, 표, 여백)을 정돈한다"],
    "visualizer": ["슬라이드·섹션마다 핵심 메시지 1개를 확인한다", "메시지를 가장 잘 보이는 도식·차트 형태를 고른다", "숫자 표기·축·범례가 원천과 일치하는지 본다"],
}


class Ctx:
    """한 번의 생성 작업 설정. preset 이 None 이면 기본 레퍼런스."""

    def __init__(self, out, preset=None, preset_dir=None):
        self.out = out
        self.preset = preset
        self.preset_dir = preset_dir
        if preset:
            self.meta = {aid: tuple(v) for aid, v in preset["departments"].items()}
        else:
            self.meta = {aid: (name, scope) for _, (aid, name, scope) in DEPARTMENTS.items() if scope}

    def connector_name(self, name):
        if self.preset:
            return self.preset.get("connectors", {}).get(name, name)
        return name


# ── 분류 ───────────────────────────────────────────────────────────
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
    return primary, [m for m in matched if m != primary][:2]


def connectors_of(uc, ctx):
    out = []
    for t in tags_of(uc):
        hint = CONNECTOR_HINTS.get(t)
        if hint:
            hint = ctx.connector_name(hint)
            if hint not in out:
                out.append(hint)
    if uc["product"] == "Claude in Chrome" and "Claude in Chrome" not in out:
        out.append("Claude in Chrome")
    return out


def load(ctx):
    raw = json.loads((ROOT / "data/academy-use-cases.raw.json").read_text(encoding="utf-8"))
    by_slug = {uc["slug"]: uc for uc in raw}
    if ctx.preset:
        picks = ctx.preset["use_cases"]
        missing = [s for s in picks if s not in by_slug]
        if missing:
            raise SystemExit(f"프리셋에 없는 유스케이스 slug: {missing}")
        bad = {v["agent"] for v in picks.values()} - set(ctx.meta)
        if bad:
            raise SystemExit(f"프리셋 departments 에 없는 에이전트: {bad}")
        source = [by_slug[s] for s in picks]
    else:
        picks, source = {}, raw
    rows = []
    for uc in source:
        primary, secondary = classify(uc)
        pick = picks.get(uc["slug"], {})
        rows.append({
            "slug": uc["slug"], "title": uc["title"], "summary": uc["summary"],
            "dept": uc["dept"], "agent": pick.get("agent") or DEPARTMENTS[uc["dept"]][0],
            "surface": SURFACES[uc["product"]][0], "product": uc["product"], "products": uc["products"],
            "primary_skill": primary, "secondary_skills": secondary,
            "connectors": connectors_of(uc, ctx), "tags": tags_of(uc), "minutes": uc["minutes"],
            "level": uc["level"], "academy_url": uc["url"], "academy_updated": uc.get("updated"),
            "phase": pick.get("phase"), "note": pick.get("note", ""),
        })
    key = (lambda r: (r["agent"], r["phase"] or 9, r["slug"]))
    return sorted(rows, key=key)


# ── 공통 유틸 ──────────────────────────────────────────────────────
def reset(path):
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True)


def yaml_list(items):
    return "[" + ", ".join(json.dumps(i, ensure_ascii=False) for i in items) + "]"


def used_skills(rows):
    used = {r["primary_skill"] for r in rows} | {s for r in rows for s in r["secondary_skills"]}
    return [s for s in CORE_SKILLS if s in used]


def skill_refs(ctx, sid):
    """출력 디렉터리 기준 skills/<sid>/references/ 의 파일 목록 (프리셋이 넣은 양식)."""
    d = ctx.out / "skills" / sid / "references"
    return sorted(p.name for p in d.glob("*.md")) if d.exists() else []


def phase_label(ctx, phase):
    return ctx.preset["phases"][str(phase)].split(" — ")[0] if ctx.preset and phase else ""


# ── catalog ────────────────────────────────────────────────────────
def write_catalog(ctx, rows):
    d = ctx.out / "catalog"
    reset(d)
    (d / "use-cases.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    cols = ["slug", "title", "dept", "agent", "surface", "primary_skill", "secondary_skills",
            "connectors", "minutes", "level", "academy_url"]
    if ctx.preset:
        cols[4:4] = ["phase", "note"]
    with (d / "use-cases.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: (" | ".join(r[c]) if isinstance(r[c], list) else r[c]) for c in cols})
    routing = {r["slug"]: {"agent": r["agent"], "skill": r["primary_skill"], "surface": r["surface"],
                           "playbook": f"playbooks/{r['agent']}/{r['slug']}.md",
                           **({"phase": r["phase"]} if r["phase"] else {})} for r in rows}
    (d / "routing.json").write_text(json.dumps(routing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ── core skills ────────────────────────────────────────────────────
def write_skills(ctx, rows):
    d = ctx.out / "skills"
    reset(d)
    by_skill = defaultdict(list)
    for r in rows:
        by_skill[r["primary_skill"]].append(r)
    for sid in used_skills(rows):
        name, summary, inputs, steps, output, gates = CORE_SKILLS[sid]
        used = by_skill[sid]
        ref_dir = d / sid / "references"
        ref_dir.mkdir(parents=True)
        if ctx.preset_dir and (ctx.preset_dir / "references" / sid).exists():
            for f in sorted((ctx.preset_dir / "references" / sid).glob("*.md")):
                shutil.copy(f, ref_dir / f.name)
        refs = skill_refs(ctx, sid)
        if not refs:
            (ref_dir / ".gitkeep").write_text("", encoding="utf-8")

        examples = ", ".join(r["title"] for r in (used or by_skill.get(sid, []))[:4])
        desc = summary + (f" 예: {examples}." if examples else "")
        depts = Counter(ctx.meta[r["agent"]][0] for r in used)
        lines = [
            "---", f"name: {sid}", f"description: {json.dumps(desc, ensure_ascii=False)}", "---",
            GENERATED_NOTE, "", f"# {name} (`{sid}`)", "", summary, "",
        ]
        if used:
            lines += [f"유스케이스 **{len(used)}건**의 주 스킬. 부서 분포: "
                      + ", ".join(f"{k} {v}" for k, v in depts.most_common()) + ".", ""]
        else:
            lines += ["이 구성에서는 다른 플레이북의 보조 스킬로만 쓴다.", ""]
        lines += ["## 입력", "", *[f"- {x}" for x in inputs], "",
                  "## 절차", "", *[f"{i}. {s}" for i, s in enumerate(steps, 1)], "",
                  "## 산출물", "", f"- {output}", "", "## 품질 게이트", ""]
        lines += [f"- `{g}` ({QUALITY_AGENTS[g][0]})" for g in gates] or \
                 ["- 별도 게이트 없음. 외부 게시·변경 동작은 사용자 승인 후 실행"]
        lines += [""]
        if refs:
            lines += ["## 참조 양식", "", "작업을 시작하기 전에 해당하는 양식을 읽고 그 구조를 따른다.", ""]
            lines += [f"- [`references/{f}`](references/{f})" for f in refs] + [""]
        lines += ["## 확장 지점", "",
                  "- `references/` — 조직 템플릿, 체크리스트, 용어집 (스킬 본문은 짧게 유지)",
                  "- `scripts/` — 계산·변환처럼 매번 같은 결과가 나와야 하는 단계", ""]
        if used:
            lines += ["## 이 스킬을 쓰는 플레이북", "",
                      "| 유스케이스 | 담당 에이전트 | 실행 환경 |" + (" 단계 |" if ctx.preset else ""),
                      "|---|---|---|" + ("---|" if ctx.preset else "")]
            for r in used:
                lines.append(f"| [{r['title']}](../../playbooks/{r['agent']}/{r['slug']}.md) | `{r['agent']}` | "
                             f"{SURFACES[r['product']][1]} |" + (f" {phase_label(ctx, r['phase'])} |" if ctx.preset else ""))
            lines.append("")
        (d / sid / "SKILL.md").write_text("\n".join(lines), encoding="utf-8")


# ── playbooks ──────────────────────────────────────────────────────
def write_playbooks(ctx, rows):
    d = ctx.out / "playbooks"
    reset(d)
    for r in rows:
        _, _, inputs, steps, output, gates = CORE_SKILLS[r["primary_skill"]]
        fm = ["---", f"id: {r['slug']}", f"title: {json.dumps(r['title'], ensure_ascii=False)}",
              f"owner_agent: {r['agent']}", f"surface: {r['surface']}"]
        if r["phase"]:
            fm.append(f"phase: {r['phase']}")
        fm += [f"primary_skill: {r['primary_skill']}", f"secondary_skills: {yaml_list(r['secondary_skills'])}",
               f"quality_gates: {yaml_list(gates)}", f"connectors: {yaml_list(r['connectors'])}",
               f"tags: {yaml_list(r['tags'])}", f"estimated_minutes: {r['minutes']}", f"level: {r['level']}",
               f"source: {r['academy_url']}", "---"]
        lines = fm + [GENERATED_NOTE, "", f"# {r['title']}", "", f"> {r['summary']}", ""]
        if r["note"]:
            lines += [f"**이 조직에서의 용도:** {r['note']}", ""]
        lines += ["| 항목 | 값 |", "|---|---|"]
        if r["phase"]:
            lines.append(f"| 도입 단계 | {phase_label(ctx, r['phase'])} |")
        lines += [
            f"| 담당 에이전트 | [`{r['agent']}`](../../agents/{r['agent']}.md) — {ctx.meta[r['agent']][0]} |",
            f"| 실행 환경 | {SURFACES[r['product']][1]} |",
            f"| 주 스킬 | [`{r['primary_skill']}`](../../skills/{r['primary_skill']}/SKILL.md) — {CORE_SKILLS[r['primary_skill']][0]} |",
        ]
        if r["secondary_skills"]:
            lines.append("| 보조 스킬 | " + ", ".join(f"[`{s}`](../../skills/{s}/SKILL.md)" for s in r["secondary_skills"]) + " |")
        lines += [
            f"| 필요 연결 | {', '.join(r['connectors']) or '없음(대화·업로드 파일만)'} |",
            f"| 예상 소요 | {r['minutes']}분 · {r['level']} |",
            f"| 원문 | [Claude Academy]({r['academy_url']}) |",
            "", "## 실행 흐름", "", f"주 스킬 `{r['primary_skill']}`의 표준 절차를 이 유스케이스에 맞춰 적용한다.", "",
            *[f"{i}. {s}" for i, s in enumerate(steps, 1)], "",
        ]
        refs = skill_refs(ctx, r["primary_skill"])
        if refs:
            lines += ["## 참조 양식", ""]
            lines += [f"- [`{f}`](../../skills/{r['primary_skill']}/references/{f})" for f in refs] + [""]
        lines += ["## 입력", "", *[f"- {x}" for x in inputs], "", "## 산출물", "", f"- {output}", "",
                  "## 품질 게이트", ""]
        lines += [f"- [`{g}`](../../agents/quality/{g}.md) — {QUALITY_AGENTS[g][1]}" for g in gates] or \
                 ["- 없음 — 결과가 바로 채널·DM에 게시되므로, 게시 전 사용자 확인 규칙을 에이전트 설정에 둔다."]
        lines += ["", "## 이 플레이북을 우리 조직에 맞출 때", "",
                  "- [ ] 실제 커넥터 이름·권한 확인 (읽기 전용인지, 쓰기가 필요한지)",
                  "- [ ] 조직 템플릿·용어 파일을 주 스킬의 `references/`에 추가",
                  "- [ ] 성공 기준(시간 절감, 정확도)을 한 줄로 정의", ""]
        p = d / r["agent"] / f"{r['slug']}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines), encoding="utf-8")


# ── agents ─────────────────────────────────────────────────────────
def guardrail_lines(ctx):
    if not ctx.preset or not ctx.preset.get("guardrails"):
        return []
    return ["## 산업 규칙 (모든 작업에 우선)", "", *[f"- {g}" for g in ctx.preset["guardrails"]], ""]


def write_agents(ctx, rows):
    d = ctx.out / "agents"
    reset(d)
    by_agent = defaultdict(list)
    for r in rows:
        by_agent[r["agent"]].append(r)
    skills = used_skills(rows)

    o = ["---", "name: orchestrator",
         "description: \"업무 요청을 받아 담당 부서 에이전트와 플레이북을 고르고, 결과물에 품질 게이트를 건다. 어느 부서 일인지 불분명한 요청의 첫 진입점.\"",
         "tools: Read, Grep, Glob, Agent", "---", GENERATED_NOTE, "", "# Orchestrator", ""]
    o += guardrail_lines(ctx)
    o += ["## 역할", "",
          "1. 요청을 `catalog/routing.json`의 유스케이스와 대조한다 (제목·태그·의도).",
          "2. 맞는 유스케이스가 있으면 그 `agent`에게 플레이북 경로와 함께 위임한다.",
          "3. 맞는 것이 없으면 아래 '패턴 판별'로 주 스킬을 고르고, 가장 가까운 부서 에이전트에 위임한다.",
          "4. 부서 에이전트의 결과물에 플레이북의 `quality_gates` 순서대로 품질 에이전트를 실행한다.",
          "5. 실행 환경(`surface`)이 현재 세션과 다르면 사용자에게 어디서 돌리는 게 맞는지 알린다.", "",
          "## 패턴 판별 (매칭되는 유스케이스가 없을 때)", "", "| 요청 신호 | 주 스킬 |", "|---|---|"]
    o += [f"| {ROUTING_SIGNALS[s]} | [`{s}`](../skills/{s}/SKILL.md) {CORE_SKILLS[s][0]} |" for s in skills]
    o += ["", "## 부서 에이전트", "", "| 에이전트 | 담당 | 플레이북 수 |", "|---|---|---|"]
    for aid in sorted(by_agent):
        name, scope = ctx.meta[aid]
        o.append(f"| [`{aid}`]({aid}.md) | {name} — {scope} | {len(by_agent[aid])} |")
    o += ["", "## 품질 에이전트", ""]
    o += [f"- [`{q}`](quality/{q}.md) — {n}: {desc}" for q, (n, desc) in QUALITY_AGENTS.items()] + [""]
    (d / "orchestrator.md").write_text("\n".join(o), encoding="utf-8")

    for aid, items in sorted(by_agent.items()):
        name, scope = ctx.meta[aid]
        sk = Counter(r["primary_skill"] for r in items)
        surf = Counter(SURFACES[r["product"]][1] for r in items)
        conns = Counter(c for r in items for c in r["connectors"])
        desc = f"{name} 업무 담당 에이전트. {scope}. 오케스트레이터가 위임한 요청을 플레이북에 따라 실행한다."
        lines = ["---", f"name: {aid}", f"description: {json.dumps(desc, ensure_ascii=False)}",
                 "tools: Read, Grep, Glob, Write, Edit, Bash, WebSearch, WebFetch", "---", GENERATED_NOTE, "",
                 f"# {name} 에이전트 (`{aid}`)", "", f"담당: {scope}", ""]
        lines += guardrail_lines(ctx)
        lines += ["## 작업 방식", "",
                  f"1. 위임받은 플레이북(`playbooks/{aid}/<slug>.md`)을 읽는다.",
                  "2. 플레이북의 `primary_skill` 스킬을 불러 표준 절차와 참조 양식을 따른다. `secondary_skills`는 필요한 단계에서만 쓴다.",
                  "3. `connectors`에 적힌 연결이 없으면 멈추고 무엇이 필요한지 보고한다 — 데이터를 지어내지 않는다.",
                  "4. 결과물과 함께 사용한 출처 목록을 오케스트레이터에 돌려준다 (품질 게이트 입력).",
                  "5. 메시지 발송·파일 삭제·외부 게시는 사용자 승인 없이 하지 않는다.", "",
                  "## 프로필", "",
                  "- 주로 쓰는 스킬: " + ", ".join(f"`{k}` {v}" for k, v in sk.most_common()),
                  "- 실행 환경: " + ", ".join(f"{k} {v}" for k, v in surf.most_common()),
                  "- 자주 필요한 연결: " + (", ".join(f"{k} {v}" for k, v in conns.most_common(6)) or "없음"), "",
                  f"## 플레이북 ({len(items)}건)", ""]
        if ctx.preset:
            lines += ["| 유스케이스 | 단계 | 주 스킬 | 실행 환경 | 용도 |", "|---|---|---|---|---|"]
            for r in items:
                lines.append(f"| [{r['title']}](../playbooks/{aid}/{r['slug']}.md) | {phase_label(ctx, r['phase'])} | "
                             f"`{r['primary_skill']}` | {SURFACES[r['product']][1]} | {r['note']} |")
        else:
            lines += ["| 유스케이스 | 주 스킬 | 실행 환경 | 소요 |", "|---|---|---|---|"]
            for r in items:
                lines.append(f"| [{r['title']}](../playbooks/{aid}/{r['slug']}.md) | `{r['primary_skill']}` | "
                             f"{SURFACES[r['product']][1]} | {r['minutes']}분 |")
        lines.append("")
        (d / f"{aid}.md").write_text("\n".join(lines), encoding="utf-8")

    q = d / "quality"
    q.mkdir()
    for qid, (qname, qdesc) in QUALITY_AGENTS.items():
        n_users = sum(1 for r in rows if qid in CORE_SKILLS[r["primary_skill"]][5])
        gate_skills = ", ".join(f"`{s}`" for s in skills if qid in CORE_SKILLS[s][5]) or "해당 없음"
        body = ["---", f"name: {qid}", f"description: {json.dumps(f'{qname}. {qdesc}', ensure_ascii=False)}",
                "tools: Read, Grep, Glob, WebSearch, WebFetch", "---", GENERATED_NOTE, "",
                f"# {qname} (`{qid}`)", "", qdesc, ""]
        body += guardrail_lines(ctx)
        body += ["## 점검 항목", "", *[f"- {c}" for c in QUALITY_CHECKS[qid]], "",
                 "## 출력 형식", "", "| # | 위치 | 판정 | 근거 | 제안 |", "|---|---|---|---|---|", "",
                 "## 적용 범위", "", f"이 게이트를 거치는 플레이북: **{n_users}건** (주 스킬 기준 — {gate_skills})", "",
                 "## 파이프라인 순서", "",
                 "`red-team-reviewer` → `source-verifier` → `editor` → `visualizer` — 플레이북에 있는 게이트만 이 순서로 실행한다.", ""]
        (q / f"{qid}.md").write_text("\n".join(body), encoding="utf-8")


# ── matrix ─────────────────────────────────────────────────────────
def write_matrix(ctx, rows):
    agents = sorted({r["agent"] for r in rows})
    skills = [s for s in CORE_SKILLS if any(r["primary_skill"] == s for r in rows)]
    grid = Counter((r["primary_skill"], r["agent"]) for r in rows)
    surf = Counter((r["primary_skill"], r["surface"]) for r in rows)
    lines = [GENERATED_NOTE, "", "# 스킬 × 에이전트 매트릭스", "",
             f"유스케이스 {len(rows)}건을 주 스킬(행)과 담당 에이전트(열)로 교차 집계했다.", "",
             "| 주 스킬 | " + " | ".join(ctx.meta[a][0] for a in agents) + " | 합계 |",
             "|---|" + "---:|" * (len(agents) + 1)]
    for sid in skills:
        cells = [str(grid[(sid, a)] or "") for a in agents]
        lines.append(f"| `{sid}` {CORE_SKILLS[sid][0]} | " + " | ".join(cells) + f" | **{sum(grid[(sid, a)] for a in agents)}** |")
    lines.append("| **합계** | " + " | ".join(str(sum(1 for r in rows if r["agent"] == a)) for a in agents)
                 + f" | **{len(rows)}** |")
    sids = [s[0] for s in SURFACES.values()]
    lines += ["", "## 스킬 × 실행 환경", "", "| 주 스킬 | " + " | ".join(v[1] for v in SURFACES.values()) + " |",
              "|---|" + "---:|" * len(sids)]
    for sid in skills:
        lines.append(f"| `{sid}` | " + " | ".join(str(surf[(sid, s)] or "") for s in sids) + " |")
    lines.append("")
    (ctx.out / "docs").mkdir(exist_ok=True)
    (ctx.out / "docs/matrix.md").write_text("\n".join(lines), encoding="utf-8")


# ── 프리셋 전용: README(도입 로드맵) + 플러그인 매니페스트 ─────────────
def write_preset_front(ctx, rows):
    p = ctx.preset
    by_phase = defaultdict(list)
    for r in rows:
        by_phase[r["phase"]].append(r)
    agents = sorted({r["agent"] for r in rows})
    lines = [GENERATED_NOTE, "", f"# Claude 에이전트·스킬 도입 구성 — {p['name']}", "", p["description"], "",
             f"유스케이스 **{len(rows)}건**, 부서 에이전트 **{len(agents)}개**, 코어 스킬 **{len(used_skills(rows))}개**, 품질 게이트 4개.", "",
             "## 전제", "", *[f"- {a}" for a in p["assumptions"]], "",
             "## 산업 규칙", "", "모든 에이전트에 우선 적용된다.", "", *[f"- {g}" for g in p["guardrails"]], ""]
    for ph in sorted(by_phase, key=lambda x: x or 9):
        items = by_phase[ph]
        conns = Counter(c for r in items for c in r["connectors"])
        lines += [f"## {p['phases'][str(ph)]}", "",
                  f"{len(items)}건 · 필요한 연결: " + (", ".join(f"{k}({v})" for k, v in conns.most_common()) or "없음"), "",
                  "| 유스케이스 | 담당 | 주 스킬 | 실행 환경 | 이 조직에서의 용도 |", "|---|---|---|---|---|"]
        for r in sorted(items, key=lambda r: r["agent"]):
            lines.append(f"| [{r['title']}](playbooks/{r['agent']}/{r['slug']}.md) | {ctx.meta[r['agent']][0]} | "
                         f"[`{r['primary_skill']}`](skills/{r['primary_skill']}/SKILL.md) | {SURFACES[r['product']][1]} | {r['note']} |")
        lines.append("")
    refs = [(s, f) for s in used_skills(rows) for f in skill_refs(ctx, s)]
    if refs:
        lines += ["## 산업 양식", "", "스킬이 작업 전에 읽는 금융사용 양식입니다. 고객사 실제 양식을 받으면 이 파일을 바꿉니다.", "",
                  "| 스킬 | 양식 |", "|---|---|"]
        lines += [f"| `{s}` | [{f}](skills/{s}/references/{f}) |" for s, f in refs] + [""]
    lines += ["## 성공 지표", "", *[f"- {m}" for m in p["success_metrics"]], "",
              "## 구성 파일", "",
              "- [`agents/orchestrator.md`](agents/orchestrator.md) — 라우터",
              "- [`agents/`](agents) — 부서 에이전트와 품질 게이트",
              "- [`skills/`](skills) — 코어 스킬과 산업 양식",
              "- [`playbooks/`](playbooks) — 유스케이스별 실행 설정",
              "- [`docs/matrix.md`](docs/matrix.md) — 스킬 × 부서 교차표",
              "- [`catalog/use-cases.csv`](catalog/use-cases.csv) — 전체 목록 (엑셀로 열 수 있음)", "",
              "이 폴더는 [기본 레퍼런스 아키텍처](../../README.md)의 `industries/" + p["id"]
              + "/preset.json`으로 생성했습니다. 고객사 맞춤은 그 파일을 복사해 고친 뒤 `python3 scripts/build.py --preset <id>`로 다시 만듭니다.", ""]
    (ctx.out / "README.md").write_text("\n".join(lines), encoding="utf-8")
    (ctx.out / ".claude-plugin").mkdir(exist_ok=True)
    (ctx.out / ".claude-plugin/plugin.json").write_text(json.dumps({
        "name": f"academy-agent-skills-{p['id']}", "version": "0.1.0",
        "description": f"{p['name']} 도입 구성 — 유스케이스 {len(rows)}건, 부서 에이전트 {len(agents)}개",
        "author": {"name": "신부헌 (Classmethod Korea)"},
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build(ctx):
    ctx.out.mkdir(parents=True, exist_ok=True)
    rows = load(ctx)
    write_catalog(ctx, rows)
    write_skills(ctx, rows)        # references 를 먼저 깔아야 플레이북이 양식 링크를 건다
    write_playbooks(ctx, rows)
    write_agents(ctx, rows)
    write_matrix(ctx, rows)
    if ctx.preset:
        write_preset_front(ctx, rows)
    label = ctx.preset["id"] if ctx.preset else "기본"
    print(f"[{label}] 유스케이스 {len(rows)}건 → 에이전트 {len({r['agent'] for r in rows})}개, "
          f"코어 스킬 {len(used_skills(rows))}개 → {ctx.out.relative_to(ROOT) if ctx.out != ROOT else '.'}")


def preset_ctx(pid):
    pdir = ROOT / "industries" / pid
    if not (pdir / "preset.json").exists():
        raise SystemExit(f"프리셋 없음: industries/{pid}/preset.json")
    return Ctx(ROOT / "dist" / pid, json.loads((pdir / "preset.json").read_text(encoding="utf-8")), pdir)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preset", help="industries/<id> 프리셋으로 dist/<id> 생성")
    ap.add_argument("--all", action="store_true", help="기본 + 모든 프리셋")
    a = ap.parse_args()
    if a.preset:
        build(preset_ctx(a.preset))
        return
    build(Ctx(ROOT))
    if a.all:
        for p in sorted((ROOT / "industries").glob("*/preset.json")):
            build(preset_ctx(p.parent.name))


if __name__ == "__main__":
    main()
