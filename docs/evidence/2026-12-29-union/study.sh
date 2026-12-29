#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
fork=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-union
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$fork/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/union.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-29-comb/outline.py >"$out/outline"
"$py" -B "$out/$p/source/build_full.py" --out "$out/union.svg"
"$py" "$here/verify.py" "$fork/clear.svg" "$out/union.svg"
scripts/draw check "$out/union.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" docs/evidence/2026-12-29-comb/read.py "$fork" "$out"
