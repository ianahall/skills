"""Bundle a round of standalone prototypes into one offline comparison page."""
import argparse, json, string
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("round", type=Path, help="Folder with brief.json and A.html, B.html, ...")
parser.add_argument("output", type=Path, help="New HTML file")
args = parser.parse_args()
data = json.loads((args.round / "brief.json").read_text(encoding="utf8"))
def require(obj, keys):
    for key in keys.split():
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            parser.error(f"Missing text for {key}")
require(data, "title task winner rival reason cost reversal")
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
with args.output.open("x", encoding="utf8") as out:
    out.write(template.replace("/*ROUND*/", payload))
print(args.output.resolve())
