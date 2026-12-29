#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-hinge
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/hinge.patch"
export PYTHONPATH="$out/$p:$plate"
facet=docs/evidence/2026-12-29-facet
"$py" -B "$facet/rim.py" >"$out/rim"
"$py" -B "$here/joint.py" >"$out/joint"
"$py" -B "$here/contact.py" >"$out/fullcontact"
bash "$facet/check.sh" "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/hinge.svg" --report "$out/report.json"
scripts/draw check "$out/hinge.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$facet/cheek.py" image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" -B "$facet/owners.py" "$out/hinge.svg"
"$py" "$here/read.py" "$parent" "$out"
"$py" "$here/eyes.py" image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" docs/evidence/2026-12-29-canthus/banks.py "$out/hinge.svg"
