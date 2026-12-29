#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
edge=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-fork
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$edge/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/fork.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/check.py" >"$out/gaps"
"$py" -B docs/evidence/2026-12-28-breeze/occlusion.py --strict >"$out/hand"
"$py" -B docs/evidence/2026-12-27-corner/probe.py >"$out/poses"
"$py" -B docs/evidence/2026-12-27-seat/banks.py >"$out/turn"
"$py" -B "$out/$p/source/build_full.py" --out "$out/fork.svg" >"$out/build"
scripts/draw check "$out/fork.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/runs.py" image.jpg "$edge/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" "$here/read.py" "$edge" "$out"
patch -d "$out" --fuzz=0 -p1 <"$here/bank.patch"
"$py" -B docs/evidence/2026-12-27-tide/sweep.py >"$out/sweep"
"$py" -B "$out/$p/source/build_full.py" --out "$out/bank.svg" >"$out/bank-build"
"$py" docs/evidence/2026-12-28-slant/fixed.py "$out/fork.svg" "$out/bank.svg"
scripts/draw check "$out/bank.svg" --ref image.jpg --pane 1024 --outdir "$out/bank" >"$out/bank.log"
"$py" "$here/bank.py" "$out"
patch -d "$out" --fuzz=0 -p1 <"$here/clear.patch"
"$py" -B "$here/check.py" >"$out/clear-turn"
"$py" -B "$here/arm.py" >"$out/clear-hand"
"$py" -B docs/evidence/2026-12-27-seat/banks.py >"$out/clear-banks"
"$py" -B docs/evidence/2026-12-27-corner/probe.py >"$out/clear-poses"
"$py" -B "$out/$p/source/build_full.py" --out "$out/clear.svg" >"$out/clear-build"
"$py" "$here/channel.py" "$edge/edge.svg" "$out/bank.svg" "$out/clear.svg"
scripts/draw check "$out/clear.svg" --ref image.jpg --pane 1024 --outdir "$out/clear" >"$out/clear.log"
