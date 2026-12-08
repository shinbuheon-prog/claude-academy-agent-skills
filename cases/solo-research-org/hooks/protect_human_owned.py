#!/usr/bin/env python3
"""PreToolUse 훅: 사람 소유 파일 쓰기 차단.

Claude Code가 Write/Edit 계열 도구를 실행하기 전에 호출한다.
표준 입력으로 받은 JSON의 tool_input.file_path 를 자산 원장과 대조해,
owner 가 human 이거나 sensitivity 가 차단인 자산이면 종료 코드 2로 막는다.
(종료 코드 2 = 도구 실행 차단, 표준 오류의 문장이 Claude에게 전달된다.)

원장 위치: $LEDGER_PATH > <프로젝트>/ledger/assets.json > 이 플러그인의 예시 원장.
원장을 읽지 못하면 막는다 — 확인하지 못한 것은 통과가 아니다.
"""
import fnmatch
import json
import os
import sys
from pathlib import Path


def find_ledger(project: Path) -> Path | None:
    candidates = []
    if os.environ.get("LEDGER_PATH"):
        candidates.append(Path(os.environ["LEDGER_PATH"]))
    candidates.append(project / "ledger" / "assets.json")
    candidates.append(Path(__file__).resolve().parent.parent / "ledger" / "assets.example.json")
    for c in candidates:
        if c.is_file():
            return c
    return None


def block(msg: str) -> None:
    print(msg, file=sys.stderr)
    sys.exit(2)


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        block("훅 입력을 읽지 못했습니다. 쓰기를 멈춥니다.")

    tool_input = event.get("tool_input") or {}
    target = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not target:
        sys.exit(0)

    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or ".").resolve()
    path = Path(target)
    path = (path if path.is_absolute() else project / path).resolve()
    try:
        rel = path.relative_to(project).as_posix()
    except ValueError:
        sys.exit(0)  # 프로젝트 밖 파일은 이 원장의 관할이 아니다

    ledger = find_ledger(project)
    if ledger is None:
        block("자산 원장을 찾지 못했습니다(ledger/assets.json). 원장 없이 쓰지 않습니다.")
    try:
        assets = json.loads(ledger.read_text(encoding="utf-8"))["assets"]
    except (OSError, ValueError, KeyError):
        block(f"자산 원장을 읽지 못했습니다: {ledger}. 원장을 고친 뒤 다시 시도하세요.")

    # 제안 파일(<이름>.proposal.<확장자>)은 사람 소유 파일 옆에 쓸 수 있다. 차단 등급에는 예외가 없다.
    is_proposal = ".proposal." in path.name

    for asset in assets:
        if not fnmatch.fnmatch(rel, asset.get("path", "")):
            continue
        if asset.get("sensitivity") == "차단":
            block(f"차단: {rel} 은(는) 민감도 '차단' 자산입니다 ({asset.get('meaning', '')}). 쓰지 않습니다.")
        if asset.get("owner") == "human" and not is_proposal:
            proposal = f"{path.stem}.proposal{path.suffix}"
            block(
                f"차단: {rel} 은(는) 사람 소유 파일입니다 ({asset.get('meaning', '')}). "
                f"덮어쓰지 말고 같은 폴더에 {proposal} 로 제안을 쓰세요."
            )
        break  # 먼저 맞은 행이 우선한다

    sys.exit(0)


if __name__ == "__main__":
    main()
