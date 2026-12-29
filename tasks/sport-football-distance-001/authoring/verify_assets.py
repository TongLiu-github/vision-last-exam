"""Check the supplied clips against the Docker staging order and task metadata."""

from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import tomllib

TASK = Path(__file__).resolve().parents[1]


def verify(folder):
    meta = tomllib.loads((TASK / "task.toml").read_text())["metadata"]
    dockerfile = (TASK / "environment/Dockerfile").read_text()
    expected = re.findall(r'^[ ]*"([a-f0-9]{64})",$', dockerfile, re.MULTILINE)
    paths = [p for p in folder.iterdir() if p.suffix.lower() == ".mp4"]
    actual = {sha256(p.read_bytes()).hexdigest(): p for p in paths}
    if len(expected) != 3 or len(paths) != 3 or set(expected) != set(actual):
        raise SystemExit("Expected the three masked 720p MP4s. Check names and SHA-256 values:\n"
                         + "\n".join(f"{p.name}  {h}" for h, p in actual.items()))
    total = Decimal(0)
    for i, digest in enumerate(expected):
        path = actual[digest]
        info = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format",
            "-of", "json", str(path.resolve()),
        ]))
        if len(info["streams"]) != 1 or info["streams"][0]["codec_type"] != "video":
            raise SystemExit(f"{path.name}: expected a single silent video stream")
        video = info["streams"][0]
        frames = int(video["nb_read_frames"])
        duration = Decimal(info["format"]["duration"])
        res = f"{video['width']}x{video['height']}"
        if (res != meta["video_resolution"]
                or Fraction(video["avg_frame_rate"]) != meta["video_fps"]
                or frames != meta["clip_frame_counts"][i]
                or duration != Decimal(str(meta["clip_durations_sec"][i]))
                or duration * meta["video_fps"] != frames):
            raise SystemExit(f"{path.name}: stream properties do not match task.toml")
        total += duration
        print(f"{path.name} -> clip_{i+1}.mp4   {frames} frames   {duration:.2f} s")
    if total != Decimal(str(meta["video_duration_sec"])):
        raise SystemExit("Total duration mismatch")
    print(f"Verified three silent clips, {total:.2f} s in total.")


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else TASK / "environment/assets")
