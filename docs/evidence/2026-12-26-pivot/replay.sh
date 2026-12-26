#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-pivot
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch "$d/turn.patch")
bash "$m/replay.sh" "$r/turn" "${patches[@]}" >"$r/turn.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/gust" "${patches[@]}" "$d/gust.patch" >"$r/gust.log"
trap - EXIT
wait "$job"
# Reconstruct the source pose for material-coordinate comparisons only.
bash "$m/stage.sh" "$r/control"
for change in "${patches[@]:0:3}"; do
    patch --fuzz=0 -p1 -d "$r/control" <"$change"
done
py=.venv/bin/python
t=docs/evidence/2026-12-25-tails
for k in turn gust; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    "$py" -B "$t/behind.py" .5 >"$r/$k.behind"
done
PYTHONPATH="$r/turn/$p:$r/turn" "$py" -B "$t/rails.py" "$r/bow" save
"$py" -B "$t/rails.py" "$r/bow"
"$py" -B docs/evidence/2026-12-16-ribbon/proof.py >"$r/proof"
"$py" -B docs/evidence/2026-12-24-rib/section.py >"$r/rib"
"$py" -B "$d/frame.py" "$r/control/$p/source/full/figure.py"
"$py" -B docs/evidence/2026-12-26-nape/marks.py
bash "$m/pose.sh" "$r/turn" >"$r/pose.log"
PYTHONPATH="$r/turn/$p:$r/turn" "$py" -B docs/evidence/2026-12-26-vault/action.py >"$r/action.log"
PYTHONPATH="$r/turn/$p:$r/turn" "$py" -B docs/evidence/2026-12-25-coil/pose.py >"$r/coil.log"
