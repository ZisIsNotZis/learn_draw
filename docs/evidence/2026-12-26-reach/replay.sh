#!/usr/bin/env bash
# Run in worktree root with a fresh destination.
set -euo pipefail
e=docs/evidence/2026-12-26-reach
m=docs/evidence/2026-12-26-gesture
b=docs/evidence/2026-12-26-vault
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
bash "$m/replay.sh" "$1" "$b/vault.patch" "$e/reach.patch"
z=$(realpath "$1")
export PYTHONPATH="$z/$p:$z"
.venv/bin/python -B "$e/check.py" >"$z/check.log"
bash "$m/pose.sh" "$z" >"$z/pose.log"
