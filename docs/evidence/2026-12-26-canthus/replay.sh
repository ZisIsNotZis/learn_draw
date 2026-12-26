#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-canthus
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" "$d/canthus.patch")
bash "$m/replay.sh" "$r/work" "${patches[@]}" >"$r/work.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/swing" "${patches[@]}" "$d/swing.patch" >"$r/swing.log"
trap - EXIT
wait "$job"
export PYTHONPATH="$r/swing/$p:$r/swing"
.venv/bin/python -B "$d/anchors.py"
.venv/bin/python -B docs/evidence/2026-12-26-reach/load.py >"$r/load.log"
.venv/bin/python -B docs/evidence/2026-12-16-ribbon/proof.py >"$r/proof.log"
.venv/bin/python -B "$i/chain.py" >"$r/chain.log"
for k in work swing; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    .venv/bin/python -B docs/evidence/2026-12-24-rib/section.py >"$r/$k/rib.log"
done
# Both candidates have the same head and locks.
export PYTHONPATH="$r/work/$p:$r/work"
bash "$m/pose.sh" "$r/work" >"$r/pose.log"
.venv/bin/python -B "$i/fringe.py" >"$r/eye.log"
.venv/bin/python -B docs/evidence/2026-12-26-vault/action.py >"$r/action.log"
.venv/bin/python -B docs/evidence/2026-12-25-coil/pose.py >"$r/coil.log"
