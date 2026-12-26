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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-flex/flex.patch)
bash "$m/replay.sh" "$r/raised" "${patches[@]}" >"$r/raised.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/coil" "${patches[@]}" docs/evidence/2026-12-26-coil/coil.patch >"$r/coil.log"
trap - EXIT
wait "$job"
for k in raised coil; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    .venv/bin/python -B docs/evidence/2026-12-26-coil/check.py
done
bash "$m/pose.sh" "$r/coil"
