#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
pitch=docs/evidence/2026-12-28-pitch
here=docs/evidence/2026-12-28-chord
mkdir "$out"
echo "5cd0c357b15dcdfb77e3257cb74c45196a8399f4c58c84d4486bef283c868920  $plate/check1/draft-fullres.png" | sha256sum -c -
run(){
    local key=$1
    local base="$out/v$key"
    mkdir -p "$base/$p"
    cp -r "$plate/$p/source" "$base/$p/"
    patch --fuzz=0 -p1 -d "$base" <"$here/chord.patch"
    if [[ $key == 84 ]]; then patch --fuzz=0 -p1 -d "$base" <"$here/lip.patch"; fi
    export PYTHONPATH="$base/$p:$plate"
    .venv/bin/python -B docs/evidence/2026-12-28-thread/planes.py >"$base/planes"
    .venv/bin/python -B "$pitch/study.py" base "$out/$key.svg"
    scripts/draw check "$out/$key.svg" --ref image.jpg --pane 1024 --outdir "$out/$key" >"$base/check.log"
}
run 52 & a=$!
run 84 & b=$!
fail=0
for id in "$a" "$b"; do wait "$id" || fail=1; done
if ((fail)); then exit 1; fi
.venv/bin/python - "$plate" "$out" <<'PY'
from pathlib import Path
from PIL import Image
from sys import argv
plate,out=map(Path,argv[1:])
for key,base in [('52',out/'52'),('84',out/'84'),('67',plate/'check1'),('36',None)]:
    if base:assert 'draft-fullres.png' in (base/'report.txt').read_text()
    path=base/'draft-fullres.png' if base else 'image.jpg'
    Image.open(path).convert('RGB').crop((405,0,1024,505)).save(out/(key+'.png'))
PY
