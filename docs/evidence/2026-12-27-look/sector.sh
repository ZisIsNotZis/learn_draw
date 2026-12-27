#!/bin/bash
# Pass the replay root with its look/ directory.
set -euo pipefail
r=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir "$r/sector"
mkdir -p "$r/sector/$p"
cp -r "$r/look/$p/source" "$r/sector/$p/"
patch --fuzz=0 -p1 -d "$r/sector" <docs/evidence/2026-12-27-look/sector.patch
export PYTHONPATH="$r/sector/$p:$r/look"
.venv/bin/python -B docs/evidence/2026-12-25-globe/exposure.py --strict
