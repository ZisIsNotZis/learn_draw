#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-crosswind
thread=docs/evidence/2026-12-28-thread
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/crosswind.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-28-selvedge/turn.py >"$out/turn"
"$py" -B docs/evidence/2026-12-16-ribbon/proof.py >"$out/proof"
"$py" -B "$thread/slice.py" >"$out/arm"
"$py" -B "$out/$p/source/build_full.py" --out "$out/crosswind.svg" --report "$out/report.json" >"$out/build"
"$py" "$thread/check.py" "$out/arm" "$out/crosswind.svg"
scripts/draw check "$out/crosswind.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/crosswind.svg" >"$out/ownership"
"$py" "$here/reach.py" "$parent/82.svg" "$out/crosswind.svg" >"$out/reach"
for test in "$here/seams" docs/evidence/2026-12-29-sash/fit docs/evidence/2026-12-28-response/path docs/evidence/2026-12-28-roll/section docs/evidence/2026-12-29-fork/arm; do
    "$py" -B "$test.py" >"$out/$(basename "$test").txt"
done
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
# Current skirt tests from Thigh, omitting Tuck's superseded shirt grid.
for test in 26-facing/clearance 28-fanout/joins 27-bias/proof 26-facing/tiling 27-crease/seams 26-bank/cross 24-grip/contact 16-grasp/support 26-gesture/smoke; do
    "$py" -B "docs/evidence/2026-12-$test.py" --strict >"$out/${test##*/}.log"
done
