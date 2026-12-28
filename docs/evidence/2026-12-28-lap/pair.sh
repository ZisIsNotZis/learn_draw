#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-28-lap
py=$PWD/.venv/bin/python
echo "f93ed6a82b74bcd1a9ce07b9b5e89c054463f2cb0a3f2a3a7ef4753b41cfcff2  $plate/check1/draft-fullres.png" | sha256sum -c -
mkdir "$out"
mkdir -p "$out/work/$p"
cp -r "$plate/$p/source" "$out/work/$p/"
for k in cloth gleam; do patch --fuzz=0 -p1 -d "$out/work" <"$here/$k.patch"; done
export PYTHONPATH="$out/work/$p:$plate"
for test in 26-gesture/smoke 26-facing/tiling 26-facing/clearance 27-tide/sweep 27-crease/seams 24-grip/contact 16-grasp/support; do
    "$py" -B docs/evidence/2026-12-"$test".py --strict >"$out/${test##*/}.log"
done
"$py" -B "$out/work/$p/source/build_full.py" --out "$out/91.svg" >"$out/build.log"
scripts/draw check "$out/91.svg" --ref image.jpg --pane 1024 --outdir "$out/91" >"$out/check.log"
"$py" "$here/cross.py" "$plate" "$out"
run() {
    scripts/draw check "$out/$1.svg" --ref image.jpg --pane 1024 --outdir "$out/$1" >"$out/$1.log"
}
run 64 & a=$!
run 27 & b=$!
fail=0
for id in "$a" "$b"; do wait "$id" || fail=1; done
if ((fail)); then exit 1; fi
for key in 27 64 91; do
    "$py" "$here/map.py" "$out/$key.svg" "$out/$key/draft-fullres.png" >"$out/$key.rows"
done
"$py" - "$plate" "$out" <<'PY'
from PIL import Image
from pathlib import Path
import sys
plate,out=map(Path,sys.argv[1:])
for key,path in [('82',plate/'check1'),('35',None)]+[(k,out/k) for k in ('27','64','91')]:
    if path:assert 'draft-fullres.png' in (path/'report.txt').read_text()
    Image.open(path/'draft-fullres.png' if path else 'image.jpg').convert('RGB').crop((0,456,1024,1024)).save(out/(key+'.png'))
PY
