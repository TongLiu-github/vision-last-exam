#!/usr/bin/env bash
# Writes {0, 1} to reward.txt. exit 0 = judged; exit 2 = verifier runtime error.
set -uo pipefail

tests_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
log_dir="${VLE_LOG_DIR:-/logs/verifier}"
py_bin="${VLE_PYTHON:-python3}"

mkdir -p "$log_dir"
rm -f "$log_dir/reward.txt" "$log_dir/report.json"

"$py_bin" "$tests_dir/evaluate.py" \
  --gt "$tests_dir/gt.json" \
  --pred "$workspace/answer.json" \
  --reward "$log_dir/reward.txt" \
  --report "$log_dir/report.json"
code=$?

if [ "$code" -ne 0 ] || [ ! -s "$log_dir/reward.txt" ]; then
  rm -f "$log_dir/reward.txt"
  echo "verifier error: evaluate.py exited with code $code"
  exit 2
fi

echo "reward: $(cat "$log_dir/reward.txt")"
exit 0
