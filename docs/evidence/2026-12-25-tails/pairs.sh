#!/usr/bin/env bash
# Keep failed terminal cuts out of the preference set.
set -eu
root=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for pair in droop:1083 pendant:1095 crosscut:1096 swing:1097 gravity:1098; do
  x=$root/${pair%:*}
  y=$2/p${pair#*:}
  mkdir -p "$y"
  for n in draft-fullres side-by-side region-1 region-2 region-3; do
    cp "$x/check1/$n.png" "$y/$n.png"
    cmp "$x/check1/$n.png" "$y/$n.png"
  done
  case $pair in pendant:*|crosscut:*) continue ;; esac
  scripts/draw compare image.jpg "$y/draft-fullres.png" --region 400,414,400,320 --zoom 2 -o "$y/07.png"
  .venv/bin/python -B - "$x/$p/build-report.json" "$y" <<'PY'
import json,sys
from PIL import Image
from pathlib import Path
report=json.load(open(sys.argv[1]))
assert not report['missing_objects'] and not report['undeclared_parts']
y=Path(sys.argv[2])
pair=Image.open(y/'07.png').convert('RGB')
for x,src in ((0,'image.jpg'),(pair.width-800,y/'draft-fullres.png')):
    assert pair.crop((x,28,x+800,668)).tobytes()==Image.open(src).convert('RGB').crop((400,414,800,734)).resize((800,640),0).tobytes()
PY
done
