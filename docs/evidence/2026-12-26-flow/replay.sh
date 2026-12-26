#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-flow
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch "$d/load.patch")
bash "$m/replay.sh" "$r/load" "${patches[@]}" >"$r/load.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/split" "${patches[@]}" "$d/split.patch" >"$r/split.log"
trap - EXIT
wait "$job"
py=.venv/bin/python
bash "$m/stage.sh" "$r/control"
for change in "${patches[@]:0:4}"; do
    patch --fuzz=0 -p1 -d "$r/control" <"$change"
done
for k in load split; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    "$py" -B "$d/grip.py" "$r/control/$p/source/full/figure.py"
    "$py" -B "$d/chain.py" >"$r/$k.chain"
    "$py" -B docs/evidence/2026-12-24-rib/section.py >"$r/$k.rib"
    "$py" -B docs/evidence/2026-12-26-pivot/forearm.py "$r/$k/$p/artwork.svg"
done
"$py" -B "$d/banks.py"
"$py" -B docs/evidence/2026-12-26-vault/action.py >"$r/actions"
bash docs/evidence/2026-12-26-wind/audit.sh "$r" load
bash "$m/pose.sh" "$r/split" >"$r/pose"
"$py" -B "$d/return.py"
