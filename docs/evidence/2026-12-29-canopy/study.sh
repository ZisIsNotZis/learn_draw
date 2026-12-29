#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-canopy
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/canopy.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/fan.py"
"$py" -B "$here/contact.py" >"$out/fit"
"$py" -B docs/evidence/2026-12-29-comb/outline.py >"$out/rings"
"$py" -B docs/evidence/2026-12-29-fork/check.py >"$out/wind"
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/canopy.svg" --report "$out/report.json"
scripts/draw check "$out/canopy.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
for dir in "$parent" "$out"; do
    PYTHONPATH="$dir/$p:$plate" "$py" -B "$here/layers.py"
    PYTHONPATH="$dir/$p:$plate" "$py" -B "$here/fixed.py" >"$out/$(basename "$dir").geometry"
done
cmp "$out/$(basename "$parent").geometry" "$out/$(basename "$out").geometry"
"$py" "$here/banks.py" "$parent/bearing.svg" "$out/canopy.svg"
"$py" "$here/read.py" "$parent" "$out"
"$py" docs/evidence/2026-12-29-parallax/areas.py "$parent/bearing.svg" "$out/canopy.svg"
"$py" -B docs/evidence/2026-12-29-fork/channel.py "$out/canopy.svg"
