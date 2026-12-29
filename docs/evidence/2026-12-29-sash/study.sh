#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-sash
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/sash.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/fit.py" >"$out/fit"
"$py" -B docs/evidence/2026-12-28-response/path.py >"$out/motion"
"$py" -B "$out/$p/source/build_full.py" --out "$out/sash.svg" --report "$out/report.json"
thread=docs/evidence/2026-12-28-thread
"$py" -B "$thread/slice.py" >"$out/widths"
"$py" "$thread/check.py" "$out/widths" "$out/sash.svg"
"$py" "$thread/routes.py" "$out/sash.svg" >"$out/routes"
"$py" docs/evidence/2026-12-29-fork/channel.py "$out/sash.svg"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/sash.svg" >"$out/ownership"
scripts/draw check "$out/sash.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/hem.py" "$parent/ink.svg" "$out/sash.svg"
