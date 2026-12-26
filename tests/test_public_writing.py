"""Check the local language tool with synthetic examples only."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCANNER = Path(__file__).resolve().parents[1] / "scripts" / "plain_language_scan.py"


class PublicWritingTests(unittest.TestCase):
    def test_scanner(self):
        subprocess.run([sys.executable, str(SCANNER), "--self-test"], check=True)

    def test_research_labels_and_links(self):
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "sample.txt"
            for text, expected in [
                ("Read the proof at https://example.org/R-009/F-004", 0),
                ("The test covers three waves.", 0),
                ("We utilized a test.", 1),
                *((label, 1) for label in ("R-009", "F-004", "FUT-011", "W4", "D11", "Phase 1A")),
            ]:
                with self.subTest(text=text):
                    draft.write_text(text, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(SCANNER), "--text", str(draft)],
                        capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
