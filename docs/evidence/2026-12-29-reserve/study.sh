#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
edge=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-reserve
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$edge/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/reserve.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/arch.py"
"$py" -B docs/evidence/2026-12-27-acting/range.py >"$out/range"
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/poses"
for key in 35 82; do
  "$py" -B "$here/build.py" "$key" "$out"
  scripts/draw check "$out/$key.svg" --ref image.jpg --pane 1024 --outdir "$out/$key" >"$out/$key.log"
done
"$py" "$here/read.py" "$edge" "$out"
"$py" -B "$out/$p/source/build_full.py" --out "$out/reserve.svg" >"$out/build"
scripts/draw check "$out/reserve.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/check.py" "$edge" "$out"
