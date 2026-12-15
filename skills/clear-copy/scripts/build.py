"""Build an offline Clear Copy review from a private project JSON file."""
import argparse
import json
import re
from pathlib import Path


def require_text(obj, keys):
    if not isinstance(obj, dict):
        raise ValueError("Expected an object")
    for key in keys:
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise ValueError("Missing text for " + key)


def build(data):
    require_text(data, ["title", "reader", "outcome", "takeaway"])
    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("Expected at least one section")
    for n, s in enumerate(sections, 1):
        try:
            require_text(s, ["name", "question", "original", "reason"])
            if "proposal" in s:
                require_text(s, ["proposal"])
            if "verify" in s:
                require_text(s, ["verify"])
            if s.get("kind", "body") not in ("hero", "heading", "body", "cta", "quote"):
                raise ValueError("Unknown kind")
        except ValueError as exc:
            raise ValueError(f"Section {n}: {exc}") from exc
    theme = data.get("theme", {})
    if not isinstance(theme, dict):
        raise ValueError("Expected theme object")
    for k in ("ink", "paper", "accent"):
        if k in theme and not re.fullmatch(r"#[0-9a-fA-F]{6}", str(theme[k])):
            raise ValueError("Use six-digit hex colours")
    template = Path(__file__).resolve().parents[1] / "assets" / "review.html"
    payload = json.dumps(data, ensure_ascii=True, allow_nan=False).replace("<", r"\u003c")
    return template.read_text(encoding="utf-8").replace("/*REVIEW_DATA*/", payload, 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        page = build(json.loads(args.source.read_text(encoding="utf-8")))
        if args.output.suffix.lower() != ".html":
            raise ValueError("Choose an .html output")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as out:
            out.write(page)
        print(args.output.resolve())
    except (ValueError, OSError) as error:
        parser.error(str(error))
