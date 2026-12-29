#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-limbus
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/limbus.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-27-acting/range.py >"$out/acting" & acting=$!
"$py" -B docs/evidence/2026-12-29-bearing/eye.py --strict >"$out/eyes" & eyes=$!
"$py" -B docs/evidence/2026-12-28-pitch/validate.py --strict >"$out/angles" & angles=$!
"$py" -B "$out/$p/source/build_full.py" --out "$out/limbus.svg" --report "$out/report.json"
failed=0
for pid in "$acting" "$eyes" "$angles"; do wait "$pid" || failed=1; done
if ((failed)); then exit 1; fi
scripts/draw check "$out/limbus.svg" --ref image.jpg --pane 1024 --outdir "$out/check" >"$out/log"
"$py" docs/evidence/2026-12-29-ink/value.py image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" -B docs/evidence/2026-12-27-panel/ownership.py "$out/limbus.svg" >"$out/ownership"
cmp "$parent/ownership" "$out/ownership"
"$py" "$here/verify.py" "$parent" "$out" >"$out/delta"
"$py" "$here/return.py" image.jpg "$parent/check/draft-fullres.png" "$out/check/draft-fullres.png"
"$py" docs/evidence/2026-12-29-tide/ownership.py "$parent/ink.svg" "$out/limbus.svg"
