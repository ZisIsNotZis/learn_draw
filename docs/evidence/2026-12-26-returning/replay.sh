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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-returning/drape.patch)
bash "$m/replay.sh" "$r/drape" "${patches[@]}" >"$r/drape.log"
export PYTHONPATH="$r/drape/$p:$r/drape"
t=docs/evidence/2026-12-26-returning
.venv/bin/python -B "$t/route.py"
.venv/bin/python -B docs/evidence/2026-12-24-tips/cut.py
.venv/bin/python -B docs/evidence/2026-12-25-tails/behind.py .5
PYTHONPATH="$PYTHONPATH:$d" .venv/bin/python -B "$t/proof.py"
