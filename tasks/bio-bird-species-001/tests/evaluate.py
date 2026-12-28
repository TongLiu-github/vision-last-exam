#!/usr/bin/env python3
"""Binary verifier: all four species must match an accepted name."""
import argparse
import json
import unicodedata
from pathlib import Path

MAX_BYTES = 4096


def norm(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    for mark in ("'", "\u2019", "\u2018"):
        text = text.replace(mark, "")
    return " ".join(text.replace("-", " ").split())


def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate keys")
    return dict(pairs)


def judge(pred_path, gt):
    if not pred_path.is_file():
        return {"error": "missing answer"}
    with pred_path.open("rb") as handle:
        raw = handle.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        return {"error": "answer too large"}
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicates)
    except (ValueError, RecursionError) as error:
        return {"error": f"invalid JSON: {error}"}
    if not isinstance(data, dict) or set(data) != {"species"}:
        return {"error": "expected exactly the key 'species'"}
    species = data["species"]
    if not isinstance(species, dict) or set(species) != set(gt):
        return {"error": "expected exactly the keys q1..q4"}
    correct = {
        key: isinstance(species[key], str)
        and norm(species[key]) in {norm(name) for name in names}
        for key, names in gt.items()
    }
    return {"correct": correct}


def main():
    parser = argparse.ArgumentParser()
    for name in ("--gt", "--pred", "--reward", "--report"):
        parser.add_argument(name, required=True, type=Path)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    report = judge(args.pred, gt)
    reward = int(bool(report.get("correct")) and all(report["correct"].values()))
    report["reward"] = reward
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    args.reward.write_text(f"{reward}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
