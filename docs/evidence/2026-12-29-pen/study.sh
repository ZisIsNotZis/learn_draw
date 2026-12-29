#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-pen
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/pen.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/check.py" >"$out/dome"
"$py" -B docs/evidence/2026-12-29-facet/rim.py >"$out/rim"
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/pen.svg" --report "$out/report.json" >"$out/build"
scripts/draw check "$out/pen.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/fills.py" "$parent/brow.svg" "$out/pen.svg"
