#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
roll=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-inlet
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$roll/band/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/inlet.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-27-tide/sweep.py >"$out/sweep"
"$py" -B docs/evidence/2026-12-28-current/banks.py >"$out/banks"
"$py" -B "$out/$p/source/build_full.py" --out "$out/inlet.svg" >"$out/build"
"$py" docs/evidence/2026-12-28-slant/fixed.py "$roll/14.svg" "$out/inlet.svg"
scripts/draw check "$out/inlet.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/columns.py" image.jpg "$roll/14/draft-fullres.png" "$out/check/draft-fullres.png"
