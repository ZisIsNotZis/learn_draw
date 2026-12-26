#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-facing
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-masses/shade.patch)
bash "$m/replay.sh" "$r/shade" "${patches[@]}" >"$r/shade.log"
export PYTHONPATH="$r/shade/$p:$r/shade"
.venv/bin/python -B "$d/clearance.py" >"$r/clear"
.venv/bin/python -B docs/evidence/2026-12-26-masses/waist.py "$r/shade/repeat.svg"
.venv/bin/python -B docs/evidence/2026-12-26-masses/bridge.py "$r/shade/check1/draft-fullres.png"
