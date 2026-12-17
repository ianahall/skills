"""Keep standalone packages in sync, allowing host-specific invocation metadata."""
from pathlib import Path
import subprocess
import sys
import unittest


class ParityTest(unittest.TestCase):
    def test_skill_parity(self):
        script = Path(__file__).resolve().parents[1] / "scripts/sync_skills.py"
        subprocess.run([sys.executable, str(script)], check=True)
