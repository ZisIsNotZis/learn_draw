#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-28-slant
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$plate/$p/source" "$out/$p/"
patch --fuzz=0 -p1 -d "$out" <"$here/shore.patch"
export PYTHONPATH="$out/$p:$plate"
py=.venv/bin/python
"$py" -B docs/evidence/2026-12-27-tide/sweep.py >"$out/sweep"
"$py" -B docs/evidence/2026-12-28-current/banks.py >"$out/banks"
"$py" -B "$out/$p/source/build_full.py" --out "$out/shore.svg"
"$py" "$here/fixed.py" "$plate/repeat.svg" "$out/shore.svg"
scripts/draw check "$out/shore.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/check.log"
"$py" "$here/gaps.py" image.jpg "$plate/check1/draft-fullres.png" "$out/check/draft-fullres.png" >"$out/gaps"
"$py" - "$plate" "$out" <<'PY'
from PIL import Image
from pathlib import Path
import sys
plate,out=map(Path,sys.argv[1:])
for key,path in [('38',plate/'check1'),('92',out/'check'),('56',None)]:
    if path: assert 'draft-fullres.png' in (path/'report.txt').read_text()
    Image.open(path/'draft-fullres.png' if path else 'image.jpg').convert('RGB').crop((0,300,1024,1024)).save(out/(key+'.png'))
PY
