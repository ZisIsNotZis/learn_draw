#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
base=$out/v73
mkdir -p "$base/$p"
cp -r "$out/v19/$p/source" "$base/$p/"
patch --fuzz=0 -p1 -d "$base" <docs/evidence/2026-12-28-cup/jaw.patch
export PYTHONPATH="$base/$p:$plate"
py=.venv/bin/python
dir=docs/evidence/2026-12-28-pitch
"$py" -B "$dir/validate.py" --strict >"$base/poses" & pid=$!
("$py" -B "$dir/study.py" base "$out/73.svg" &&
 scripts/draw check "$out/73.svg" --ref image.jpg --pane 1024 --outdir "$out/73" >"$base/check.log") & render=$!
fail=0
for job in "$pid" "$render"; do wait "$job" || fail=1; done
if ((fail)); then exit 1; fi
"$py" - "$out" <<'PY'
from PIL import Image
from pathlib import Path
import sys
out=Path(sys.argv[1])
Image.open(out/'73/draft-fullres.png').convert('RGB').crop((405,0,1024,505)).save(out/'73.png')
PY
