#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-glaze
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/glaze.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-29-facet/rim.py >"$out/rim"
"$py" -B docs/evidence/2026-12-29-attention/roof.py >"$out/roof"
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/glaze.svg" --report "$out/report.json" >"$out/build"
scripts/draw check "$out/glaze.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/bands.py" image.jpg "$parent/82/draft-fullres.png" "$out/check/draft-fullres.png" >"$out/bands"
