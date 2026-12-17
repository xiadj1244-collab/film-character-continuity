import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/film-character-continuity/scripts/brief.py"
sys.path.insert(0, str(SCRIPT.parent))
from brief import compile_shots, unique


class TestBrief(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "examples/dual.json").read_text(encoding="utf8"))

    def test_dual(self):
        a, b = compile_shots(self.data)
        for text in [a, b]:
            self.assertIn(self.data["lock"], text)
            self.assertIn("图5 仅限体态", text)
            self.assertIn("图2–4 仅限服装", text)
        self.assertIn("9:16", a)
        self.assertIn("3:4", b)
        self.data["shots"][0]["change"] = "只校正全身脸型，保留肤色与原明度"
        retry, accepted = compile_shots(self.data)
        self.assertNotEqual(retry, a)
        self.assertEqual(accepted, b)

    def test_ambiguous(self):
        for roles in [["identity"], ["hair"], ["identity", "outfit"], [], ["other"]]:
            with self.subTest(roles=roles), self.assertRaises(ValueError):
                compile_shots({**self.data, "sources": {**self.data["sources"], "X": roles}})

    def test_missing_identity(self):
        del self.data["sources"]["图1"]
        with self.assertRaises(ValueError):
            compile_shots(self.data)

    def test_duplicate_json(self):
        with self.assertRaises(ValueError):
            json.loads('{"A":1,"A":2}', object_pairs_hook=unique)

    def test_invalid_shot(self):
        for field, value in [("ratio", "0:1"), ("view", "mirror"), ("change", "")]:
            self.data["shots"][1][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                compile_shots(self.data)
            self.setUp()

    def test_cli(self):
        output = subprocess.check_output([sys.executable, SCRIPT, ROOT / "examples/ferry.json"])
        self.assertEqual(output.decode().splitlines(), (ROOT / "examples/briefs.txt").read_text(encoding="utf8").splitlines())
        self.assertEqual(len(output.decode().strip().split("\n\n")), 4)
