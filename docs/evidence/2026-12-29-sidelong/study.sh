#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
parent=$(realpath "$2")
out=$(realpath "$3")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-sidelong
py=.venv/bin/python
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$parent/$p/source" "$out/$p/"
patch -d "$out" --fuzz=0 -p1 <"$here/sidelong.patch"
export PYTHONPATH="$out/$p:$plate"
"$py" -B docs/evidence/2026-12-29-facet/rim.py >"$out/rim"
"$py" -B docs/evidence/2026-12-29-attention/roof.py
"$py" -B docs/evidence/2026-12-29-parallax/clearance_check.py >"$out/contacts"
bash "$here/run.sh" "$out"
"$py" "$here/read.py" "$parent" "$out"
(cd "$out" && sha256sum -c "$OLDPWD/$here/SHA256SUMS")
"$py" "$here/open.py" "$parent/82.svg" "$out/36.svg" "$out/91.svg" "$out/54.svg"
bash docs/evidence/2026-12-29-facet/check.sh "$out"
