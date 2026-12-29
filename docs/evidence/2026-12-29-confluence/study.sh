#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-confluence
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/confluence.patch"
export PYTHONPATH="$out/$p:$plate"
thread=docs/evidence/2026-12-28-thread
"$py" -B "$out/$p/source/build_full.py" --out "$out/confluence.svg" --report "$out/report.json" >"$out/build"
"$py" -B "$thread/slice.py" >"$out/arm"
"$py" "$thread/check.py" "$out/arm" "$out/confluence.svg"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/confluence.svg" >"$out/ownership"
scripts/draw check "$out/confluence.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" "$here/flow.py" image.jpg "$parent/82/draft-fullres.png" "$out/check/draft-fullres.png" >"$out/flow"
"$py" "$here/light.py" "$out/confluence.svg"
bash "$here/verify.sh" "$out"
"$py" "$here/under.py" "$out/confluence.svg" >"$out/under"
