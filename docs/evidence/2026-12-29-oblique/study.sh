#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-oblique
py=.venv/bin/python
ca=docs/evidence/2026-12-29-canopy
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/oblique.patch"
export PYTHONPATH="$out/$p:$plate"
for test in "$ca/fan" "$ca/contact" docs/evidence/2026-12-29-comb/outline docs/evidence/2026-12-29-hinge/joint docs/evidence/2026-12-29-facet/rim docs/evidence/2026-12-29-attention/roof; do
    "$py" -B "$test.py" >"$out/$(basename "$test").log"
done
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/oblique.svg" --report "$out/report.json" >"$out/build"
scripts/draw check "$out/oblique.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" -B docs/evidence/2026-12-29-fork/arm.py >"$out/arm"
"$py" docs/evidence/2026-12-29-fork/channel.py "$parent/takein.svg" "$out/oblique.svg"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/oblique.svg" >"$out/ownership"
cmp "$parent/ownership" "$out/ownership"
"$py" docs/evidence/2026-12-28-glance/lash.py image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" docs/evidence/2026-12-29-sidelong/open.py "$parent/takein.svg" "$out/oblique.svg"
