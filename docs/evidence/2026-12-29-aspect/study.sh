#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-aspect
py=.venv/bin/python
ca=docs/evidence/2026-12-29-canopy
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/aspect.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$ca/fan.py"
"$py" -B "$ca/contact.py" >"$out/fit"
"$py" -B docs/evidence/2026-12-29-comb/outline.py >"$out/rings"
"$py" -B docs/evidence/2026-12-29-fork/check.py >"$out/wind"
for script in docs/evidence/2026-12-29-hinge/joint docs/evidence/2026-12-29-sailor/fit docs/evidence/2026-12-29-facet/rim docs/evidence/2026-12-29-attention/roof docs/evidence/2026-12-29-fork/arm; do "$py" -B "$script.py" >"$out/$(basename "$script").txt"; done
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/aspect.svg" --report "$out/report.json"
scripts/draw check "$out/aspect.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/aspect.svg" >"$out/ownership"
"$py" "$here/sections.py" image.jpg "$parent/82/draft-fullres.png" "$out/check/draft-fullres.png" >"$out/sections"
