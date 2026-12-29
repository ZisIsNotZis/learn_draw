#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
edge=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-drape
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$edge/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/drape.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/project.py" "$edge/edge.svg"
"$py" -B docs/evidence/2026-12-28-roll/section.py >"$out/section"
"$py" -B docs/evidence/2026-12-27-tide/sweep.py >"$out/sweep"
"$py" -B docs/evidence/2026-12-28-current/banks.py >"$out/banks"
bash docs/evidence/2026-12-28-thigh/check.sh "$plate" "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/drape.svg" >"$out/build"
"$py" -B "$here/measure.py" "$edge/edge.svg" "$out/drape.svg"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/drape.svg"
scripts/draw check "$out/drape.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/read.py" "$edge" "$out"
