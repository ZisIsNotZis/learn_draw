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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch")
bash "$m/replay.sh" "$r/fold" "${patches[@]}" >"$r/fold.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/bound" "${patches[@]}" "$d/bound.patch" >"$r/bound.log"
trap - EXIT
wait "$job"
py=.venv/bin/python
for k in fold bound; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    "$py" -B docs/evidence/2026-12-25-laprise/seam.py >"$r/$k.seam"
    "$py" -B docs/evidence/2026-12-25-rail/mesh.py >"$r/$k.mesh"
    "$py" -B "$d/sections.py" >"$r/$k.sections"
done
"$py" -B "$d/tiling.py" >"$r/tiles"
"$py" -B "$d/clearance.py" >"$r/cross"
"$py" docs/evidence/2026-12-25-laprise/bands.py "$r"/{fold,bound}/check1/draft-fullres.png
