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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-yoke/cap.patch)
bash "$m/replay.sh" "$r/cap" "${patches[@]}" >"$r/cap.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/sweep" "${patches[@]}" docs/evidence/2026-12-26-yoke/sweep.patch >"$r/sweep.log"
trap - EXIT
wait "$job"
D=docs/evidence/2026-12-26-yoke
k=docs/evidence/2026-12-26-fork
py=.venv/bin/python
bash "$m/stage.sh" "$r/control"
for change in "${patches[@]:0:10}"; do
    patch -p1 --fuzz=0 -d "$r/control" <"$change"
done
for name in cap sweep; do
    export PYTHONPATH="$r/$name/$p:$r/$name"
    "$py" -B "$D/fixed.py" "$r/control/$p/source/full/figure.py"
    "$py" -B "$D/sections.py" >"$r/$name.row"
    "$py" -B "$D/support.py" >"$r/$name.support"
    "$py" -B "$k/probe.py" >"$r/$name.fork"
    "$py" -B docs/evidence/2026-12-26-flow/banks.py >"$r/$name.banks"
    "$py" -B docs/evidence/2026-12-24-rib/section.py >"$r/$name.rib"
done
"$py" -B "$D/turn.py" >"$r/turn.log"
bash docs/evidence/2026-12-26-wind/audit.sh "$r" cap
bash "$m/pose.sh" "$r/sweep" >"$r/pose"
"$py" "$k/shoulder.py" "$r"/{cap,sweep}/"$p"/artwork.svg
"$py" "$k/ink.py" "$r"/{cap,sweep}/check1/draft-fullres.png
