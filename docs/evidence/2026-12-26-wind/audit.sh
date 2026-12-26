#!/usr/bin/env bash
# Recheck shared roots, cuff guidance, arm clearance and coplanar contact.
set -euo pipefail
root=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
o=docs/evidence/2026-12-24
py=$PWD/.venv/bin/python
for v in "${@:2}"; do
    z=$root/$v
    export PYTHONPATH="$z/$p:$z"
    "$py" -B docs/evidence/2026-12-25-taper/guide.py >"$z/guide.log"
    "$py" -B "$o-sleevewind/clearance.py" --guide >"$z/clearance.log"
    "$py" -B "$o-lockdepth/contact.py" >"$z/contact.log"
    echo "$v checked"
done
