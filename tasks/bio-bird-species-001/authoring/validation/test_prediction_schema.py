#!/usr/bin/env python3
"""Verifier checks: letter case is ignored; naming two species in one slot fails."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
GT = json.loads((TASK / "tests/gt.json").read_text(encoding="utf-8"))
GOOD = {key: names[0] for key, names in GT.items()}


def reward(species):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "answer.json").write_text(json.dumps({"species": species}), encoding="utf-8")
        env = dict(os.environ, VLE_WORKSPACE_DIR=tmp, VLE_LOG_DIR=str(root / "log"),
                   VLE_PYTHON=sys.executable)
        subprocess.run(["bash", str(TASK / "tests/test.sh")], env=env, check=True,
                       capture_output=True)
        return int((root / "log/reward.txt").read_text())


class VerifierTest(unittest.TestCase):
    def test_letter_case_is_ignored(self):
        for style in (str.lower, str.upper, str.title, str.swapcase):
            with self.subTest(style=style.__name__):
                self.assertEqual(reward({k: style(v) for k, v in GOOD.items()}), 1)

    def test_every_accepted_name(self):
        for key, names in GT.items():
            for name in names:
                with self.subTest(key=key, name=name):
                    self.assertEqual(reward({**GOOD, key: name.upper()}), 1)

    def test_two_names_fail(self):
        keys = list(GT)
        for i, key in enumerate(keys):
            right = GOOD[key]
            other = GOOD[keys[(i + 1) % len(keys)]]
            guesses = {
                "slash": f"{right} / {other}",
                "or": f"{right} or {other}",
                "comma": f"{other}, {right}",
                "list": [right, other],
                "synonyms": f"{right} ({GT[key][-1]})",
            }
            for label, guess in guesses.items():
                with self.subTest(key=key, form=label):
                    self.assertEqual(reward({**GOOD, key: guess}), 0)


if __name__ == "__main__":
    unittest.main()
