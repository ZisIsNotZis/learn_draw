#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch")
bash "$m/replay.sh" "$r/rear" "${patches[@]}" >"$r/rear.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/forward" "${patches[@]}" "$i/forward.patch" >"$r/forward.log"
trap - EXIT
wait "$job"
export PYTHONPATH="$r/rear/$p:$r/rear"
.venv/bin/python -B "$i/chain.py" >"$r/chain.log"
for k in rear forward; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    .venv/bin/python -B docs/evidence/2026-12-24-rib/section.py >"$r/$k/rib.log"
    bash "$m/pose.sh" "$r/$k" >"$r/$k/pose.log"
done
