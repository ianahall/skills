"""CLI regression tests for the standalone HTML builders."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUILDERS = {
    "clear": ROOT / "skills/clear-copy/scripts/build.py",
    "five": ROOT / "skills/give-me-five/scripts/build.py",
}


def copy_data():
    return {
        "title": "Copy title", "reader": "reader", "outcome": "outcome",
        "takeaway": "takeaway", "scope": "scope", "unknown": "TOP_SECRET",
        "theme": {"ink": "#222222", "unknown": "NESTED_SECRET"},
        "sections": [{"name": "Intro", "question": "Question?",
                      "original": "Original", "reason": "Reason",
                      "unknown": "SECTION_SECRET"}],
    }


def round_data():
    return {
        "title": "Round title", "task": "task", "roundId": "round-1",
        "assumptions": [], "constraints": [], "criteria": ["first"],
        "options": [{"name": "Alpha", "description": "A", "unknown": "OPTION_SECRET"},
                    {"name": "Beta", "description": "B"}],
        "unknown": "ROUND_SECRET", "winner": "A", "rival": "B",
        "reason": "reason-marker", "cost": "cost-marker", "reversal": "reverse-marker",
    }


class BuilderTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.round_dir = self.base / "round"
        self.round_dir.mkdir()

    def run_cli(self, which, *args):
        return subprocess.run([sys.executable, str(BUILDERS[which]), *map(str, args)],
                              capture_output=True, text=True)

    def write_json(self, path, data):
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def make_copy(self, **changes):
        data = copy_data()
        data.update(changes)
        return self.write_json(self.base / "copy.json", data)

    def make_round(self, **changes):
        data = round_data()
        data.update(changes)
        self.write_json(self.round_dir / "brief.json", data)
        (self.round_dir / "A.html").write_text('<p>Alpha</p>', encoding="utf-8")
        (self.round_dir / "B.html").write_text('<p>Beta</p>', encoding="utf-8")
        return self.round_dir

    def test_clear_copy_defaults_sanitization_and_script_escaping(self):
        src = self.make_copy()
        out = self.base / "copy.html"
        self.assertEqual(self.run_cli("clear", src, out).returncode, 0)
        page = out.read_text(encoding="utf-8")
        for secret in ("TOP_SECRET", "NESTED_SECRET", "SECTION_SECRET"):
            self.assertNotIn(secret, page)
        src = self.make_copy(sections=[{"name": "N", "question": "Q",
            "original": "close </script> tag", "reason": "R"}])
        out2 = self.base / "escaped.html"
        self.assertEqual(self.run_cli("clear", src, out2).returncode, 0)
        escaped = out2.read_text(encoding="utf-8")
        self.assertIn(r"close \u003c/script> tag", escaped)
        self.assertNotIn("close </script> tag", escaped)

    def test_clear_copy_exclusive_output_and_invalid_types(self):
        src, out = self.make_copy(), self.base / "copy.html"
        self.assertEqual(self.run_cli("clear", src, out).returncode, 0)
        self.assertNotEqual(self.run_cli("clear", src, out).returncode, 0)
        for i, data in enumerate((
            {"sections": "bad"},
            {"sections": [{"name": "N", "question": "Q", "original": "O", "reason": "R", "kind": []}]},
            {"theme": []},
            {"sections": [{"name": "N", "question": "Q", "original": "O", "reason": "R", "proposal": 4}]},
        )):
            bad = self.make_copy(**data)
            target = self.base / f"bad-{i}.html"
            self.assertNotEqual(self.run_cli("clear", bad, target).returncode, 0)

    def test_five_defaults_sanitization_round_id_and_criteria(self):
        directory = self.make_round()
        out = self.base / "five.html"
        self.assertEqual(self.run_cli("five", directory, out).returncode, 0)
        page = out.read_text(encoding="utf-8")
        self.assertIn("round-1", page)
        for secret in ("ROUND_SECRET", "OPTION_SECRET"):
            self.assertNotIn(secret, page)
        for criteria in ([str(i) for i in range(n)] for n in range(1, 6)):
            directory = self.make_round(criteria=criteria)
            out = self.base / ("criteria" + str(len(criteria)) + ".html")
            self.assertEqual(self.run_cli("five", directory, out).returncode, 0)
        self.assertNotEqual(self.run_cli("five", self.make_round(roundId=3), self.base / "bad-id.html").returncode, 0)

    def test_five_blind_and_normal_verdict_validation(self):
        src = self.make_round()
        normal = self.base / "normal.html"
        self.assertEqual(self.run_cli("five", src, normal).returncode, 0)
        self.assertIn('id="verdict"', normal.read_text())
        self.assertIn("reason-marker", normal.read_text())
        for case in ("flag", "json", "absent"):
            data = round_data()
            data["blind"] = case != "flag"
            if case == "absent":
                for key in ("winner", "rival", "reason", "cost", "reversal"):
                    del data[key]
            self.write_json(src / "brief.json", data)
            out = self.base / f"{case}.html"
            args = ["--blind"] if case == "flag" else []
            self.assertEqual(self.run_cli("five", src, out, *args).returncode, 0)
            page = out.read_text()
            for spoiler in ('id="verdict"', '"winner"', '"rival"', "reason-marker",
                            "cost-marker", "reverse-marker", "SECRET"):
                self.assertNotIn(spoiler, page)
        data.pop("blind")
        self.write_json(src / "brief.json", data)
        self.assertNotEqual(self.run_cli("five", src, self.base / "empty.html").returncode, 0)

    def test_both_builders_protect_files_during_rebuilds(self):
        sources = {"five": self.make_round(), "clear": self.make_copy(roundId="copy-r2")}
        for name, source in sources.items():
            out = self.base / f"{name}.html"
            self.assertEqual(self.run_cli(name, source, out).returncode, 0)
            self.assertNotEqual(self.run_cli(name, source, out).returncode, 0)
            self.assertEqual(self.run_cli(name, source, out, "--replace").returncode, 0)
            if name == "clear":
                self.assertIn("copy-r2", out.read_text())
            link = self.base / f"{name}-link.html"
            link.symlink_to(out)
            arbitrary = self.base / "arbitrary.html"
            arbitrary.write_text("hello", encoding="utf-8")
            for other, dest in [(name, link), (name, arbitrary),
                                ("clear" if name == "five" else "five", out)]:
                before = dest.read_bytes()
                self.assertNotEqual(self.run_cli(other, sources[other], dest, "--replace").returncode, 0)
                self.assertEqual(dest.read_bytes(), before)
            self.assertTrue(link.is_symlink())

    def test_five_rejects_invalid_field_types(self):
        cases = [
            {"criteria": []}, {"criteria": ["x"] * 6}, {"blind": "true"},
            {"winner": "B"}, {"criteria": "bad"}, {"criteria": [1]}, {"fixed": []},
            {"roundId": []}, {"options": "bad"},
            {"options": [{"name": "Alpha", "description": "A"}, {"name": "Beta", "description": 1}]},
        ]
        for i, changes in enumerate(cases):
            directory = self.make_round(**changes)
            self.assertNotEqual(self.run_cli("five", directory, self.base / f"invalid-{i}.html").returncode, 0)

    def test_ui_exports_include_updated_review_and_viewer_behaviors(self):
        copy_out = self.base / "review-ui.html"
        self.assertEqual(self.run_cli("clear", self.make_copy(), copy_out).returncode, 0)
        review_html = copy_out.read_text(encoding="utf-8")
        self.assertIn("let tab='Review'", review_html)
        self.assertIn("button('copy',copyLabel,'primary')", review_html)
        self.assertIn("Still open: ", review_html)
        self.assertIn("Click again to reset", review_html)
        self.assertIn("button('nextOpen','Next open'", review_html)
        self.assertIn(".badge.flag", review_html)
        self.assertIn("copy(state[j].value,x)", review_html)

        five_out = self.base / "viewer-ui.html"
        self.assertEqual(self.run_cli("five", self.make_round(difficultCase="Hard case"), five_out).returncode, 0)
        viewer_html = five_out.read_text(encoding="utf-8")
        self.assertIn('id="difficult"', viewer_html)
        self.assertIn('"difficultCase": "Hard case"', viewer_html)
        self.assertIn("'Note on '+label(", viewer_html)
        self.assertIn('class="note-btn"', viewer_html)
        self.assertIn("button.onclick=()=>preview(i)", viewer_html)


if __name__ == "__main__":
    unittest.main()
