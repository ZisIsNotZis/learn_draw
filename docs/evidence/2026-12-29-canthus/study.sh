#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
vault=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-canthus
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$vault/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/window.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B "$here/temple.py"
"$py" -B docs/evidence/2026-12-29-vault/geometry.py --strict
"$py" -B docs/evidence/2026-12-27-acting/range.py >"$out/range"
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/poses"
"$py" -B "$out/$p/source/build_full.py" --out "$out/window.svg" >"$out/build"
scripts/draw check "$out/window.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/banks.py" "$vault/vault.svg" "$out/window.svg"
"$py" "$here/compare.py" "$vault" "$out"
