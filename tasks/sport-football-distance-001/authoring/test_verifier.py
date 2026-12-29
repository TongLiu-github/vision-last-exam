"""Run the real offline entrypoints in disposable directories, without Docker."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TASK = Path(__file__).resolve().parents[1]
VALID = '{"q1":3,"q2":75.35}'


class GradingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.work = base / "workspace"
        self.work.mkdir()
        self.pred = self.work / "answer.json"
        self.logs = base / "logs"
        self.env = dict(os.environ, VLE_WORKSPACE_DIR=str(self.work),
                        VLE_LOG_DIR=str(self.logs), VLE_PYTHON=sys.executable)

    def invoke(self, script):
        subprocess.run(["bash", TASK / script], cwd=self.work, env=self.env,
                       check=True, timeout=10)

    def check(self, expected, payload=None):
        if payload is not None:
            data = payload.encode() if isinstance(payload, str) else payload
            self.pred.write_bytes(data)
        self.invoke("tests/test.sh")
        self.assertEqual((self.logs / "reward.txt").read_text(), f"{expected}\n")
        report = json.loads((self.logs / "report.json").read_text())
        self.assertEqual(report["reward"], expected)
        self.assertFalse((self.logs / "reward.json").exists())
        return report

    def test_oracle_nop_and_stale_logs(self):
        self.check(0)
        self.invoke("solution/solve.sh")
        self.assertEqual(json.loads(self.pred.read_text()), json.loads(VALID))
        self.assertEqual(self.check(1)["q2"]["absolute_error_m"], "0.00")
        self.pred.unlink()
        self.check(0)

    def test_endpoints_and_number_formats(self):
        for value in ("72.85", "77.85", "75", "7.285e1", "7785e-2", "75.3500"):
            with self.subTest(value=value):
                report = self.check(1, '{"q2":' + value + ',"q1":3}')
                self.assertEqual(report["q2"]["tolerance_m"], "2.50")

    def test_never_round(self):
        for value in ("72.8499999999999999999999999999999999999",
                      "77.8500000000000000000000000000000000001", "72.84", "77.86",
                      "72.35", "78.35"):
            with self.subTest(value=value):
                report = self.check(0, '{"q1":3,"q2":' + value + '}')
                self.assertFalse(report["q2"]["pass"])

    def test_both_required(self):
        for choice in (1, 2):
            report = self.check(0, json.dumps({"q1": choice, "q2": 75.35}))
            self.assertTrue(report["q2"]["pass"])
            self.assertFalse(report["q1"]["pass"])
        report = self.check(0, '{"q1":3,"q2":60}')
        self.assertTrue(report["q1"]["pass"])
        self.assertEqual(report["q2"]["absolute_error_m"], "15.35")

    def test_keys_and_shape(self):
        for data in ("", "null", "[]", "true", "{}", "{", VALID + "{}", b"\xff",
                     '{"q1":3}', '{"q2":75.35}', '{"q1":3,"q2":75,"x":1}',
                     '{"q1":1,"q1":3,"q2":75}', '{"q1":3,"q2":75,"q2":75}',
                     '{"q1 ":3,"q1":3,"q2":75}', '{"q1":3," q2":75}',
                     r'{"q1":3,"q2":35,"q\u0032":75}', "[" * 1500 + "]" * 1500):
            with self.subTest(data=str(data)[:70]):
                self.assertFalse(self.check(0, data)["valid_format"])

    def test_bad_values_and_extreme_numbers(self):
        for token in ('"3"', "true", "false", "null", "[]", "{}", "0", "-1", "4", "3.0", "3e0"):
            self.assertFalse(self.check(0, '{"q1":' + token + ',"q2":75}')["valid_format"])
        for token in ('"75"', "true", "null", "{}", "[]", "NaN", "Infinity",
                      "-Infinity", "-75.35", "1e1000000", "1e-1000000", "9" * 4000,
                      "1e999999999999999999999999999999999"):
            with self.subTest(token=token[:60]):
                self.check(0, '{"q1":3,"q2":' + token + '}')

    def test_size_limit(self):
        self.check(1, VALID.ljust(4096))
        self.check(0, VALID.ljust(4097))

    def test_nonregular_files(self):
        target = self.work / "other.json"
        target.write_text(VALID)
        self.pred.symlink_to(target)
        self.check(0)
        self.pred.unlink()
        os.mkfifo(self.pred)
        self.check(0)
        self.pred.unlink()
        self.pred.mkdir()
        self.check(0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
