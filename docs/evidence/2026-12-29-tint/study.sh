#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
roll=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-tint
thread=docs/evidence/2026-12-28-thread
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$roll/band/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/tint.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-28-current/banks.py >"$out/banks"
"$py" -B docs/evidence/2026-12-28-selvedge/turn.py >"$out/turn"
"$py" -B docs/evidence/2026-12-16-ribbon/proof.py >"$out/proof"
"$py" -B "$thread/slice.py" >"$out/arm"
"$py" -B "$out/$p/source/build_full.py" --out "$out/tint.svg" >"$out/build"
"$py" "$thread/check.py" "$out/arm" "$out/tint.svg"
scripts/draw check "$out/tint.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/gaps.py" image.jpg "$roll/14/draft-fullres.png" "$out/check/draft-fullres.png"
