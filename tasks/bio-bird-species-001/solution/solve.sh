#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'JSON' > "$workspace/answer.json"
{
  "species": {
    "q1": "Poecile palustris",
    "q2": "Poecile montanus",
    "q3": "Acrocephalus dumetorum",
    "q4": "Anthus richardi"
  }
}
JSON
