"""Build an offline Clear Copy review from a private project JSON file."""
import argparse
import json
import re
from pathlib import Path

from _preview import fields, payload, write_page

MARKER = "<!doctype html><!-- clear-copy review -->"


def build(data):
    public = fields(data, "title reader outcome takeaway", "scope roundId")
    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("Expected at least one section")
    public["sections"] = []
    for n, section in enumerate(sections, 1):
        try:
            item = fields(section, "name question original reason", "proposal verify kind")
            if item.get("kind", "body") not in ("hero", "heading", "body", "quote", "cta"):
                raise ValueError("Unknown kind")
            public["sections"].append(item)
        except ValueError as error:
            raise ValueError(f"Section {n}: {error}") from error
    if "theme" in data:
        theme = fields(data["theme"], "", "ink paper accent type")
        for key in ("ink", "paper", "accent"):
            if key in theme and not re.fullmatch(r"#[0-9a-fA-F]{6}", theme[key]):
                raise ValueError("Use six-digit hex colours")
        if theme.get("type", "serif") not in ("serif", "sans"):
            raise ValueError("Use serif or sans for theme.type")
        public["theme"] = theme
    template = Path(__file__).resolve().parents[1] / "assets" / "review.html"
    return template.read_text(encoding="utf-8").replace("/*REVIEW_DATA*/", payload(public), 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--replace", action="store_true", help="Rebuild a generated working review")
    args = parser.parse_args()
    try:
        page = build(json.loads(args.source.read_text(encoding="utf-8")))
        write_page(args.output, page, MARKER, args.replace)
        print(args.output.resolve())
    except (ValueError, OSError) as error:
        parser.error(str(error))
