#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-takein
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/takein.patch"
export PYTHONPATH="$out/$p:$plate"
prev=docs/evidence/2026-12-29-confluence
"$py" -B "$out/$p/source/build_full.py" --out "$out/takein.svg" --report "$out/report.json" >"$out/build"
"$py" "$prev/under.py" "$out/takein.svg" >"$out/under"
"$py" "$prev/light.py" "$out/takein.svg"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/takein.svg" >"$out/ownership"
scripts/draw check "$out/takein.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
bash "$here/verify.sh" "$out"
"$py" "$here/compare.py" "$parent/confluence.svg" "$out/takein.svg" "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
