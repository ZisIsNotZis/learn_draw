#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-crescent
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/crescent.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-29-facet/rim.py >"$out/rim"
bash "$here/check.sh" "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/crescent.svg" --report "$out/report.json"
scripts/draw check "$out/crescent.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/read.py" "$parent" "$out"
"$py" docs/evidence/2026-12-29-hinge/eyes.py image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" docs/evidence/2026-12-29-canthus/banks.py "$out/crescent.svg"
"$py" docs/evidence/2026-12-29-parallax/areas.py "$parent/bearing.svg" "$out/crescent.svg"
"$py" "$here/frame.py" image.jpg "$parent/check/draft-fullres.png"
