# syntax=docker/dockerfile:1
FROM python:3.11-slim AS media
COPY assets/ /inputs/
# Map by content so local filenames cannot change the order or reveal the source.
RUN python3 - <<'PY'
from hashlib import sha256
from pathlib import Path
from shutil import copyfile

expected = (
    "9f066c5db070663aa6bdc4b1c951f5e024a8efa65889204e66f685fa703c1295",
    "9c7218eb18b64e37e5ec517c335afc4aa11d25b4e1dfa04986e71a06826804f2",
    "9e986d9223d065d55c30d3d93c61787a8000a6854434545c907b81c0125b08dd",
)
clips = [p for p in Path("/inputs").iterdir() if p.suffix.lower() == ".mp4"]
by_hash = {sha256(p.read_bytes()).hexdigest(): p for p in clips}
if len(clips) != 3 or set(by_hash) != set(expected):
    raise SystemExit("Expected the three original masked 720p MP4 clips. Check environment/assets/.")
out = Path("/clips")
out.mkdir()
for index, digest in enumerate(expected, 1):
    copyfile(by_hash[digest], out / f"{index:02d}.mp4")
PY

FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir numpy scipy pillow opencv-python-headless
WORKDIR /workspace
COPY --from=media /clips/ /workspace/
CMD ["sleep", "infinity"]
