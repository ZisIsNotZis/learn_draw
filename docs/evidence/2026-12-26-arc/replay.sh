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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-arc/lift.patch)
bash "$m/replay.sh" "$r/lift" "${patches[@]}" >"$r/lift.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/arc" "${patches[@]}" docs/evidence/2026-12-26-arc/arc.patch >"$r/arc.log"
trap - EXIT
wait "$job"
c=docs/evidence/2026-12-26-arc
n=docs/evidence/2026-12-26-nape
bash "$m/stage.sh" "$r/control"
for change in "${patches[@]:0:8}"; do
    patch -p1 --fuzz=0 -d "$r/control" <"$change"
done
for k in control lift arc; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    .venv/bin/python -B "$c/axis.py"
    .venv/bin/python -B "$n/marks.py"
    if [[ $k != control ]]; then
        .venv/bin/python -B docs/evidence/2026-12-26-vault/action.py >"$r/$k.action"
        .venv/bin/python -B "$n/frame.py" "$r/control/$p/source/full/figure.py"
        bash "$m/pose.sh" "$r/$k" >"$r/$k.pose"
    fi
done
