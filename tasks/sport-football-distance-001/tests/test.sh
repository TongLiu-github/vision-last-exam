#!/usr/bin/env bash
set -euo pipefail

here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
logs="${VLE_LOG_DIR:-/logs/verifier}"
mkdir -p "$logs"
rm -f -- "$logs/reward.txt" "$logs/report.json"
"${VLE_PYTHON:-python3}" -I "$here/evaluate.py" \
    --gt "$here/gt.json" --pred "$workspace/answer.json" \
    --report "$logs/report.json" --reward "$logs/reward.txt"
test -s "$logs/reward.txt" && test -s "$logs/report.json"
