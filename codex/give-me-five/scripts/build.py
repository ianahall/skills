"""Bundle a round of standalone prototypes into one offline comparison page."""
import argparse, json, string
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("round", type=Path, help="Folder with brief.json and A.html, B.html, ...")
parser.add_argument("output", type=Path, help="New HTML file")
parser.add_argument("--replace", action="store_true", help="Rebuild a previously generated viewer in place")
args = parser.parse_args()
data = json.loads((args.round / "brief.json").read_text(encoding="utf8"))
def require(obj, keys):
    for key in keys.split():
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            parser.error(f"Missing text for {key}")
require(data, "title task winner rival reason cost reversal")
for key in ("assumptions", "criteria", "constraints"):
    values = data.get(key, [])
    if not isinstance(values,list) or any(not isinstance(v,str) or not v.strip() for v in values):
        parser.error(key+" must be an array of nonempty strings")
if "criteria" in data and len(data["criteria"]) not in (2,3):
    parser.error("Provide two or three criteria in priority order")
for key in ("difficultCase", "fixed"):
    if key in data:
        require(data, key)
items = data.get("options")
if not isinstance(items, list) or not 2 <= len(items) <= 26:
    parser.error("Expected 2–26 options")
letters = string.ascii_uppercase[:len(items)]
if data["winner"] == data["rival"] or any(data[k] not in list(letters) for k in ("winner","rival")):
    parser.error("Choose distinct winner and rival letters from " + letters)
for letter, item in zip(letters, items):
    require(item, "name description")
    item["html"] = (args.round / (letter+".html")).read_text(encoding="utf8")
    if not item["html"].strip():
        parser.error(f"Empty prototype {letter}")
template = (Path(__file__).resolve().parents[1]/"assets/viewer.html").read_text(encoding="utf8")
payload = json.dumps(data, ensure_ascii=True).replace("<", r"\u003c")
args.output.parent.mkdir(parents=True, exist_ok=True)
page = template.replace("/*ROUND*/", payload)
if args.replace and args.output.exists():
    import tempfile
    if args.output.is_symlink() or not args.output.read_bytes()[:160].startswith(b'<!doctype html><!-- give-me-five viewer -->'):
        parser.error("Only generated viewers can be replaced")
    with tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False, mode="w", encoding="utf8") as out:
        out.write(page)
    Path(out.name).replace(args.output)
else:
    with args.output.open("x", encoding="utf8") as out:
        out.write(page)
print(args.output.resolve())
