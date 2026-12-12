"""Run with python3 -m unittest discover -s tests from the repo root."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tmp"
        scratch.mkdir(exist_ok=True)
        home = tempfile.TemporaryDirectory(dir=scratch, prefix="test home ")
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)
        self.codex = self.home / ".agents/skills"
        self.claude = self.home / ".claude/skills"

    def cli(self, *args, expected=0):
        run = subprocess.run([sys.executable, str(ROOT / "install.py"), *args],
                             env={**os.environ, "HOME": str(self.home)},
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)

    def test_preview_check_apply_remove(self):
        both = ("--claude", "--codex")
        self.cli(*both)
        self.cli(*both, "--check", expected=1)
        self.assertEqual(list(self.home.iterdir()), [])
        self.cli(*both, "--apply")
        self.cli(*both, "--apply")
        self.cli(*both, "--check")
        for folder in (self.codex, self.claude):
            self.assertEqual(len(list(folder.iterdir())), 6)
            for skill in folder.iterdir():
                self.assertTrue(skill.is_symlink())
                self.assertEqual(skill.resolve(), ROOT / skill.name)
                self.assertTrue((skill / "SKILL.md").is_file())
        self.cli("--codex", "--remove")
        self.assertEqual(list(self.codex.iterdir()), [])
        self.cli("--claude", "--check")
        self.cli(*both, "--remove")
        self.assertEqual(list(self.claude.iterdir()), [])

    def test_conflicts_are_preserved(self):
        self.claude.mkdir(parents=True)
        marker = self.claude / "council"
        marker.write_text("existing file")
        foreign = self.claude / "review"
        foreign.symlink_to(self.home / "missing")
        self.cli("--codex", "--claude", "--apply", expected=1)
        self.assertFalse(self.codex.exists())
        self.cli("--claude", "--remove")
        self.assertEqual(marker.read_text(), "existing file")
        self.assertTrue(foreign.is_symlink())

    def test_requires_explicit_tool(self):
        self.cli("--apply", expected=2)
        self.assertEqual(list(self.home.iterdir()), [])
