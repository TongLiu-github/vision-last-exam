# Author checks

This task uses the three masked 720p clips in `environment/assets/`. The solver sees only the prompt and the numbered MP4 files. Keep this directory, the original footage, the task manifest, ground truth and reference solution outside the solver workspace.

## Inputs

The Dockerfile maps each MP4 by SHA-256, so renaming files does not change clip numbers. Re-encoding changes the digest. The final image contains only the three clips in `/workspace/`. The task uses the public broadcast exception because faces and venue features remain visible.

From the task root, run these checks with Python 3.11+ and FFprobe.

```bash
python3 authoring/verify_assets.py
python3 authoring/test_verifier.py
```

To reproduce the excerpts from the original local 720p50 download, use Bash, GNU sha256sum, a C++17 compiler and FFmpeg with libx264. Supply a new output directory outside the task.

```bash
bash authoring/rebuild.sh /path/to/source.mp4 /tmp/drop-kick-rebuild
python3 authoring/verify_assets.py /tmp/drop-kick-rebuild
```

The script verifies the source hash before decoding. The mask coordinates and interpolation are in `masks.cpp`. The output matched all three reference digests with FFmpeg 7.1.6 on this build. Encoder versions and CPU settings can affect the MP4 bytes. Review changed clips before changing any digests.

## Container checks

From the repository root, with Docker running and Harbor 0.31.0 installed, run the following. Apply the benchmark's network isolation during solver trials.

```bash
python3 scripts/validate_tasks.py tasks/sport-football-distance-001
harbor run -p tasks/sport-football-distance-001 --agent oracle
harbor run -p tasks/sport-football-distance-001 --agent nop
```

Expected rewards are 1 for the reference answer and 0 for an empty workspace. See [PILOT.md](PILOT.md) for what has actually been tested.
