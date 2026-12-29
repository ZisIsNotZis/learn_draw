#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-sailor
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/sailor.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/fit.py" >"$out/fit"
bash "$here/verify.sh" "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/sailor.svg" --report "$out/report.json"
thread=docs/evidence/2026-12-28-thread
"$py" "$thread/check.py" "$out/widths" "$out/sailor.svg"
"$py" "$thread/routes.py" "$out/sailor.svg" >"$out/routes"
"$py" docs/evidence/2026-12-29-fork/channel.py "$out/sailor.svg"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/sailor.svg" >"$out/ownership"
scripts/draw check "$out/sailor.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/bands.py" image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" "$here/compare.py" "$parent" "$out"
