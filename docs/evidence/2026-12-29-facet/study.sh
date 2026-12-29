#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-facet
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/facet.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/rim.py" >"$out/rim"
bash "$here/check.sh" "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/facet.svg" --report "$out/report.json"
scripts/draw check "$out/facet.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/read.py" "$parent" "$out"
PYTHONPATH="$parent/$p:$plate" "$py" -B "$here/support.py" >"$out/prior"
"$py" -B "$here/support.py" >"$out/current"
cmp "$out/prior" "$out/current"
fork=docs/evidence/2026-12-29-fork
"$py" -B "$fork/check.py" >"$out/wind"
"$py" -B "$fork/arm.py" >"$out/arm"
"$py" -B "$fork/channel.py" "$parent/bearing.svg" "$out/facet.svg"
"$py" docs/evidence/2026-12-29-parallax/areas.py "$out/facet.svg"
"$py" "$here/cheek.py" image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" -B "$here/owners.py" "$parent/bearing.svg" "$out/facet.svg"
