#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-28-lap
py=$PWD/.venv/bin/python
mkdir "$out/return"
cp -r "$out/work/." "$out/return/"
patch --fuzz=0 -p1 -d "$out/return" <"$here/braid.patch"
export PYTHONPATH="$out/return/$p:$plate"
"$py" -B docs/evidence/2026-12-26-facing/tiling.py >"$out/braid.log"
"$py" -B docs/evidence/2026-12-26-gesture/smoke.py
"$py" -B "$out/return/$p/source/build_full.py" --out "$out/46.svg" >"$out/46.build"
scripts/draw check "$out/46.svg" --ref image.jpg --pane 1024 --outdir "$out/46" >"$out/46.log"
"$py" "$here/map.py" "$out/46.svg" "$out/46/draft-fullres.png" >"$out/46.rows"
