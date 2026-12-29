#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-dart
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/dart.patch"
export PYTHONPATH="$out/$p:$plate"
for test in 29-crosswind/seams 29-sash/fit 28-response/path 16-ribbon/proof 28-selvedge/turn 28-thread/slice 29-corner/channel; do
    "$py" -B "docs/evidence/2026-12-$test.py" >"$out/${test##*/}.log"
done
"$py" -B "$out/$p/source/build_full.py" --out "$out/dart.svg" --report "$out/report.json" >"$out/build"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/dart.svg" >"$out/ownership"
"$py" docs/evidence/2026-12-29-sash/hem.py "$parent/skin.svg" "$out/dart.svg" >"$out/hem"
scripts/draw check "$out/dart.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" docs/evidence/2026-12-28-thread/check.py "$out/slice.log" "$out/dart.svg"
