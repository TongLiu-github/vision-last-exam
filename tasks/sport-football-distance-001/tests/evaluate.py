"""Offline, all-or-nothing grading for a clip index and a measured distance."""

import argparse
import json
import os
import stat
from decimal import Decimal, DecimalException, MAX_EMAX, MIN_EMIN, localcontext
from pathlib import Path

MAX_BYTES = 4096
TOLERANCE = Decimal("3.00")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result or key != key.strip():
            raise ValueError("duplicate or padded key")
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError("nonfinite numeric literal")


def read_answer(path):
    # Avoid following links or waiting on a FIFO in the shared workspace.
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(path, flags), "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError("regular file required")
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("file too large")
    obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys,
                     parse_float=Decimal, parse_constant=reject_constant)
    if type(obj) is not dict or set(obj) != {"q1", "q2"}:
        raise ValueError("expected exactly q1 and q2")
    if type(obj["q1"]) is not int or obj["q1"] not in (1, 2, 3):
        raise ValueError("invalid clip number")
    if type(obj["q2"]) not in (int, Decimal):
        raise ValueError("distance must be numeric")
    distance = Decimal(obj["q2"])
    if not distance.is_finite() or distance < 0:
        raise ValueError("invalid distance")
    return obj["q1"], distance


def grade(path, truth):
    try:
        index, distance = read_answer(path)
    except (OSError, ValueError, DecimalException, OverflowError, RecursionError):
        return {"reward": 0, "valid_format": False, "error": "Missing or invalid answer"}

    target = truth["q2"]
    correct = index == truth["q1"]
    # Compare the exact input directly with both bounds. Never round a prediction.
    within = target - TOLERANCE <= distance <= target + TOLERANCE
    with localcontext() as ctx:
        ctx.prec = MAX_BYTES + 8
        ctx.Emax, ctx.Emin = MAX_EMAX, MIN_EMIN
        error = abs(distance - target)
    return {
        "reward": int(correct and within),
        "valid_format": True,
        "q1": {"pass": correct, "clip": index},
        "q2": {"pass": within, "estimate_m": str(distance),
               "absolute_error_m": str(error), "tolerance_m": str(TOLERANCE)},
    }


def main():
    parser = argparse.ArgumentParser()
    for flag in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + flag, type=Path, required=True)
    args = parser.parse_args()
    truth = json.loads(args.gt.read_text(encoding="utf-8"), parse_float=Decimal)
    result = grade(args.pred, truth)
    args.report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(result["reward"]) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
