#!/bin/bash
# Build the working portrait once from tracked inputs. No teacher or previous run.
set -euo pipefail
here=docs/evidence/2026-12-29-brow
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
out=$(realpath "$1")
bash docs/evidence/2026-12-26-gesture/stage.sh "$out"
while read -r layer; do
    patch --batch --forward --fuzz=0 -p1 -d "$out" <"$layer"
done <"$here/layers.txt"
export PYTHONPATH="$out/$p:$out"
.venv/bin/python -B "$out/$p/source/build_full.py" --out "$out/brow.svg" --report "$out/report.json"
(cd "$out" && echo '5d1861fcb25ca86fe69b386a057b0097473590bea0d06fc2ceb6297151a968f1  brow.svg' | sha256sum -c -)
