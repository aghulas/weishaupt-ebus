"""The pages of docs/ and evidence/ that scripts, profiles, records, schemas and workflows cite exist, at the cited place."""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = re.compile(r"(?<![\w./-])(?:docs|evidence|bench|schemas)/[\w./-]*[\w-]\.md\b")


class TestCitedPages(unittest.TestCase):
    def test_every_cited_page_exists(self):
        listed = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True)
        if listed.returncode:
            self.skipTest("not a git checkout")
        missing = []
        for name in listed.stdout.split("\0"):
            path = ROOT / name
            if name.endswith((".md", ".svg", ".png")) or not path.is_file():
                continue
            for n, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").split("\n"), 1):
                missing += [f"{name}:{n}: {page}" for page in PAGE.findall(line) if not (ROOT / page).is_file()]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
