#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
reserve=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-vault
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$reserve/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/vault.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-29-reserve/arch.py
"$py" -B "$here/geometry.py" --strict
"$py" -B docs/evidence/2026-12-27-acting/range.py >"$out/range"
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/poses"
"$py" -B "$here/control.py" "$out/still.svg"
scripts/draw check "$out/still.svg" --ref image.jpg --pane 1024 --outdir "$out/still" >"$out/still.log"
"$py" -B "$out/$p/source/build_full.py" --out "$out/vault.svg" >"$out/build"
scripts/draw check "$out/vault.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/read.py" "$reserve" "$out"
