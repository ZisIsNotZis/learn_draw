#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
fork=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-bearing
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$fork/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/bearing.patch"
export PYTHONPATH="$out/$p:$plate"
forksrc=docs/evidence/2026-12-29-fork
"$py" -B "$here/pose.py" >"$out/pose"
"$py" -B "$here/eye.py" >"$out/eye"
"$py" -B docs/evidence/2026-12-29-comb/outline.py >"$out/outline"
"$py" -B "$forksrc/check.py" >"$out/gaps"
"$py" -B "$forksrc/arm.py" >"$out/arm"
"$py" -B docs/evidence/2026-12-27-corner/probe.py >"$out/corner"
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/pitch"
"$py" -B "$out/$p/source/build_full.py" --out "$out/bearing.svg" --report "$out/report.json"
"$py" "$forksrc/channel.py" "$out/bearing.svg"
scripts/draw check "$out/bearing.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/sections.py" image.jpg "$fork/clear/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/bearing.svg"
"$py" -B docs/evidence/2026-12-28-thread/routes.py "$out/bearing.svg"
"$py" -B "$here/border.py" "$out/bearing.svg"
