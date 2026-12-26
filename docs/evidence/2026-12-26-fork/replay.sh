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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch)
bash "$m/replay.sh" "$r/rear" "${patches[@]}" >"$r/rear.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/fork" "${patches[@]}" docs/evidence/2026-12-26-fork/fork.patch >"$r/fork.log"
trap - EXIT
wait "$job"
k=docs/evidence/2026-12-26-fork
for v in rear fork; do
    export PYTHONPATH="$r/$v/$p:$r/$v"
    .venv/bin/python -B "$k/probe.py" >"$r/$v.probe"
    .venv/bin/python -B docs/evidence/2026-12-26-flow/banks.py >"$r/$v.banks"
done
bash docs/evidence/2026-12-26-wind/audit.sh "$r" rear fork
.venv/bin/python "$k/ink.py" "$r"/{rear,fork}/check1/draft-fullres.png
.venv/bin/python "$k/shoulder.py" "$r"/{rear,fork}/"$p"/artwork.svg
