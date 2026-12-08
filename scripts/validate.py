"""저장소 구조 검증: 프론트매터, 상대 링크, 플레이북↔스킬↔에이전트 참조, 카탈로그 일관성."""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# 인자 없으면 저장소 루트(기본 레퍼런스), 있으면 그 폴더(예: dist/finance)를 검사한다
ROOT = (REPO / sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO
errors = []


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"프론트매터 없음: {path.relative_to(ROOT)}")
        return {}
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        if v.startswith("["):
            v = json.loads(v)
        elif v.startswith('"'):
            v = json.loads(v)
        out[k.strip()] = v
    return out


skills = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
agents = {p.stem for p in (ROOT / "agents").glob("*.md")}
quality = {p.stem for p in (ROOT / "agents/quality").glob("*.md")}

for p in (ROOT / "skills").glob("*/SKILL.md"):
    fm = frontmatter(p)
    if fm.get("name") != p.parent.name:
        errors.append(f"스킬 name 불일치: {p.relative_to(ROOT)}")
    if not fm.get("description") or len(fm["description"]) > 1024:
        errors.append(f"스킬 description 없음/과다: {p.relative_to(ROOT)}")

for p in list((ROOT / "agents").glob("*.md")) + list((ROOT / "agents/quality").glob("*.md")):
    fm = frontmatter(p)
    if fm.get("name") != p.stem or not fm.get("description"):
        errors.append(f"에이전트 프론트매터 오류: {p.relative_to(ROOT)}")

catalog = json.loads((ROOT / "catalog/use-cases.json").read_text(encoding="utf-8"))
if ROOT == REPO:
    expected = len(json.loads((REPO / "data/academy-use-cases.raw.json").read_text(encoding="utf-8")))
else:
    preset = json.loads((REPO / "industries" / ROOT.name / "preset.json").read_text(encoding="utf-8"))
    expected = len(preset["use_cases"])
if len(catalog) != expected:
    errors.append(f"카탈로그 {len(catalog)}건 ≠ 기대 {expected}건")

playbooks = list((ROOT / "playbooks").glob("*/*.md"))
if len(playbooks) != len(catalog):
    errors.append(f"플레이북 {len(playbooks)}개 ≠ 카탈로그 {len(catalog)}건")
for p in playbooks:
    fm = frontmatter(p)
    if fm.get("owner_agent") != p.parent.name or fm["owner_agent"] not in agents:
        errors.append(f"담당 에이전트 오류: {p.relative_to(ROOT)}")
    for s in [fm.get("primary_skill"), *fm.get("secondary_skills", [])]:
        if s not in skills:
            errors.append(f"없는 스킬 {s}: {p.relative_to(ROOT)}")
    for g in fm.get("quality_gates", []):
        if g not in quality:
            errors.append(f"없는 품질 게이트 {g}: {p.relative_to(ROOT)}")

# 모든 Markdown 상대 링크가 실제 파일을 가리키는지
link_re = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")
md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts
            and not (ROOT == REPO and "dist" in p.relative_to(REPO).parts)]
n_links = 0
for p in md_files:
    for m in link_re.finditer(p.read_text(encoding="utf-8")):
        target = m.group(1)
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        n_links += 1
        if not (p.parent / target).resolve().exists():
            errors.append(f"깨진 링크 {target}: {p.relative_to(ROOT)}")

if errors:
    print(f"실패 {len(errors)}건")
    for e in errors[:50]:
        print(" -", e)
    sys.exit(1)
print(f"통과 — 스킬 {len(skills)}, 에이전트 {len(agents)} + 품질 {len(quality)}, "
      f"플레이북 {len(playbooks)}, Markdown {len(md_files)}개, 내부 링크 {n_links}개 확인")
