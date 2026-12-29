#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
fork=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-relief
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$fork/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/relief.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/probe.py"
"$py" -B "$out/$p/source/build_full.py" --out "$out/relief.svg" --report "$out/report.json"
"$py" "$here/verify.py" "$fork/clear.svg" "$out/relief.svg"
scripts/draw check "$out/relief.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" docs/evidence/2026-12-29-comb/read.py "$fork" "$out"
