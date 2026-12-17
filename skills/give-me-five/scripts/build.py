"""Bundle a round of standalone prototypes into one offline comparison page."""
import argparse
import json
import string
from html import escape
from pathlib import Path

from _preview import fields, payload, write_page

MARKER = "<!doctype html><!-- give-me-five viewer -->"


def recommendation(data, letters):
    pick = fields(data, "winner rival reason cost reversal")
    winner, rival = pick["winner"], pick["rival"]
    if winner == rival or {winner, rival} - set(letters):
        raise ValueError("Choose distinct winner and rival letters from " + letters)
    lines = [f"Pick {winner} · Runner-up {rival}", pick["reason"],
             "Tradeoff — " + pick["cost"], "When to switch — " + pick["reversal"]]
    return ('<details id="verdict"><summary>Reveal recommendation</summary>'
            + "".join(f"<p>{escape(line)}</p>" for line in lines) + "</details>")


def build(folder, blind=False):
    data = json.loads((folder / "brief.json").read_text(encoding="utf-8"))
    public = fields(data, "title task", "difficultCase fixed roundId")
    if not isinstance(data.get("blind", False), bool):
        raise ValueError("blind must be a JSON boolean")
    for key in ("assumptions", "criteria", "constraints"):
        if key not in data:
            continue
        values = data[key]
        if not isinstance(values, list) or any(not isinstance(x, str) or not x.strip() for x in values):
            raise ValueError(key + " must be an array of nonempty strings")
        if key == "criteria" and not 1 <= len(values) <= 5:
            raise ValueError("Provide one to five criteria in priority order")
        public[key] = values
    options = data.get("options")
    if not isinstance(options, list) or not 2 <= len(options) <= 26:
        raise ValueError("Expected 2–26 options")
    letters = string.ascii_uppercase[:len(options)]
    verdict = "" if blind or data.get("blind") else recommendation(data, letters)
    public["options"] = []
    for letter, option in zip(letters, options):
        item = fields(option, "name description")
        item["html"] = (folder / (letter + ".html")).read_text(encoding="utf-8")
        if not item["html"].strip():
            raise ValueError("Empty prototype " + letter)
        public["options"].append(item)
    template = Path(__file__).resolve().parents[1] / "assets" / "viewer.html"
    # Substitute into the template only. Text in the verdict may itself contain a marker.
    head, tail = template.read_text(encoding="utf-8").split("<!--VERDICT-->")
    return head + verdict + tail.replace("/*ROUND*/", payload(public), 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("round", type=Path, help="Folder containing brief.json, A.html, B.html, ...")
    parser.add_argument("output", type=Path)
    parser.add_argument("--blind", action="store_true", help="Omit the recommendation entirely")
    parser.add_argument("--replace", action="store_true", help="Rebuild a generated working viewer")
    args = parser.parse_args()
    try:
        write_page(args.output, build(args.round, args.blind), MARKER, args.replace)
        print(args.output.resolve())
    except (ValueError, OSError) as error:
        parser.error(str(error))
