#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-nape
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch "$d/seat.patch")
bash "$m/replay.sh" "$r/seat" "${patches[@]}" >"$r/seat.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/veil" "${patches[@]}" "$d/veil.patch" >"$r/veil.log"
trap - EXIT
wait "$job"
# Reconstruct the source pose for material-coordinate comparisons only.
bash "$m/stage.sh" "$r/control"
for change in "${patches[@]:0:3}"; do
    patch --fuzz=0 -p1 -d "$r/control" <"$change"
done
py=.venv/bin/python
for k in seat veil; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    "$py" -B "$d/frame.py" "$r/control/$p/source/full/figure.py"
    bash "$m/pose.sh" "$r/$k" >"$r/$k/pose.log"
done
"$py" -B docs/evidence/2026-12-26-canthus/anchors.py
"$py" -B docs/evidence/2026-12-26-vault/action.py >"$r/actions.log"
"$py" -B docs/evidence/2026-12-25-coil/pose.py >"$r/coil.log"
"$py" "$d/axis.py"
for k in control seat veil; do
    PYTHONPATH="$r/$k/$p:$r/$k" "$py" -B "$d/marks.py"
done
for k in seat veil; do
    PYTHONPATH="$r/$k/$p:$r/$k" "$py" -B "$d/orbits.py"
done
