#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-facing
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
bash "$m/stage.sh" "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-shelter/shelter.patch docs/evidence/2026-12-27-register/register.patch docs/evidence/2026-12-27-canopy/canopy.patch docs/evidence/2026-12-27-corner/return.patch)
for change in "${patches[@]}"; do patch --fuzz=0 -p1 -d "$r" <"$change"; done
export PYTHONPATH="$r/$p:$r"
test ! -e "$r/image.jpg"
py=$PWD/.venv/bin/python
"$py" -B docs/evidence/2026-12-27-corner/probe.py >"$r/return.log"
"$py" -B docs/evidence/2026-12-26-yoke/turn.py >"$r/turn.log" & pid=$!
"$py" -B "$m/smoke.py"
(cd "$r"; "$py" -B "$p/source/build_full.py" --out study.svg --report study.json >build.log)
wait "$pid"
grep -q 'fill="url(#wash-near-strand)"' "$r/study.svg"
