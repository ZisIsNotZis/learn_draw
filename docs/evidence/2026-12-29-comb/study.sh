#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
fork=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-comb
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$fork/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/comb.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/fit.py" --strict >"$out/fit"
"$py" -B "$here/outline.py" >"$out/outline"
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/poses"
"$py" -B "$out/$p/source/build_full.py" --out "$out/comb.svg" >"$out/build"
scripts/draw check "$out/comb.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" -B "$here/owners.py" "$fork/clear.svg" "$out/comb.svg"
"$py" "$here/read.py" "$fork" "$out"
