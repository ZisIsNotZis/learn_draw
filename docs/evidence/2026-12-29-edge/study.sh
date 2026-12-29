#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
tint=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-edge
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$tint/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/edge.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-27-corner/probe.py >"$out/poses"
"$py" -B docs/evidence/2026-12-27-seat/banks.py >"$out/turn"
"$py" -B "$out/$p/source/build_full.py" --out "$out/edge.svg" >"$out/build"
scripts/draw check "$out/edge.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/edge.py" "$out/edge.svg"
"$py" "$here/compare.py" "$tint" "$out"
