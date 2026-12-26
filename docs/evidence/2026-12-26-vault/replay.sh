#!/usr/bin/env bash
# Use a new destination in the worktree or elsewhere. No archived renders needed.
set -euo pipefail
b=docs/evidence/2026-12-26-vault
m=docs/evidence/2026-12-26-gesture
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
bash "$m/replay.sh" "$1" "$b/vault.patch"
z=$(realpath "$1")
PYTHONPATH="$z/$p:$z" .venv/bin/python -B "$b/action.py" >"$z/action.log"
bash "$m/pose.sh" "$z" >"$z/pose.log"
PYTHONPATH="$z/$p:$z" .venv/bin/python -B "$b/reveal.py" >"$z/reveal.log"
.venv/bin/python "$m/read.py" image.jpg "$z/check1/draft-fullres.png"
