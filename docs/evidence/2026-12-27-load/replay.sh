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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-shelter/shelter.patch docs/evidence/2026-12-27-register/register.patch docs/evidence/2026-12-27-canopy/canopy.patch docs/evidence/2026-12-27-corner/return.patch docs/evidence/2026-12-27-arch/arch.patch docs/evidence/2026-12-27-span/span.patch docs/evidence/2026-12-27-look/look.patch docs/evidence/2026-12-27-load/load.patch)
q=docs/evidence/2026-12-27-load
bash "$m/replay.sh" "$r/load" "${patches[@]}" >"$r/load.log" & a=$!
bash "$m/replay.sh" "$r/fold" "${patches[@]}" "$q/fold.patch" >"$r/fold.log" & b=$!
fail=0
for pid in "$a" "$b"; do wait "$pid" || fail=1; done
if (( fail )); then exit 1; fi
for n in load fold; do
    export PYTHONPATH="$r/$n/$p:$r/$n"
    .venv/bin/python -B docs/evidence/2026-12-27-span/seam.py
    .venv/bin/python -B docs/evidence/2026-12-16-hand/visibility.py
    bash docs/evidence/2026-12-26-wind/audit.sh "$r" "$n"
    awk '$5<=0{exit 1}' "$r/$n/guide.log"
done
.venv/bin/python -B "$q/roll.py" -1 0 1
.venv/bin/python -B "$q/pose.py" -1 0 1
