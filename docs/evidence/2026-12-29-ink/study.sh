#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-ink
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/ink.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-29-parallax/clearance_check.py >"$out/contacts"
"$py" -B docs/evidence/2026-12-27-acting/range.py >"$out/acting"
"$py" -B docs/evidence/2026-12-29-bearing/eye.py --strict >"$out/eyes"
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/angles"
"$py" -B "$out/$p/source/build_full.py" --out "$out/ink.svg" --report "$out/report.json"
scripts/draw check "$out/ink.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/value.py" image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/ink.svg" >"$out/ownership"
cmp "$parent/ownership" "$out/ownership"
"$py" "$here/verify.py" "$parent" "$out" >"$out/delta"
