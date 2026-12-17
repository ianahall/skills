"""Check the standalone skill copies. Pass --write to regenerate shared files."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills/give-me-five"
TARGET = ROOT / "codex/give-me-five"
HELPER = Path("scripts/_preview.py")
CLAUDE_ONLY = b"disable-model-invocation: true\n"


def files(folder):
    return {p.relative_to(folder) for p in folder.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update shared copies without deleting extras")
    args = parser.parse_args()
    expected = {p: (SOURCE / p).read_bytes() for p in files(SOURCE)}
    expected[HELPER] = (ROOT / "skills/clear-copy" / HELPER).read_bytes()
    targets = {SOURCE / HELPER: expected[HELPER]}
    entry = Path("SKILL.md")
    if expected[entry].count(CLAUDE_ONLY) != 1:
        sys.exit("Check Claude explicit-only metadata")
    expected[entry] = expected[entry].replace(CLAUDE_ONLY, b"", 1)
    targets.update({TARGET / path: contents for path, contents in expected.items()})
    issues = []
    for path, contents in targets.items():
        if path.is_file() and path.read_bytes() == contents:
            continue
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(contents)
        else:
            issues.append("Out of sync: " + str(path.relative_to(ROOT)))
    metadata = Path("agents/openai.yaml")
    for path in files(TARGET) - set(expected) - {metadata}:
        issues.append("Review extra Codex file: " + str(path))
    if not (TARGET / metadata).is_file() or "  allow_implicit_invocation: false" not in (
            TARGET / metadata).read_text(encoding="utf-8").splitlines():
        issues.append("Check Codex explicit-only metadata")
    if issues:
        sys.exit("\n".join(issues))
    print("Shared skill files match.")


if __name__ == "__main__":
    main()
