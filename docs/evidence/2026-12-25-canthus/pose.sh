#!/usr/bin/env bash
# Validate the actual aperture and contact around the moving globe.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
b=docs/evidence/2026-12-25-globe
py=$PWD/.venv/bin/python
x=$(realpath "$1")
export PYTHONPATH=$x/$p:$x
"$py" -B "$b/../2026-12-24-lash/contact.py" >"$x/contact"
awk '$5<=0||$8<=0{exit 1} END{if(NR!=18)exit 1}' "$x/contact"
"$py" -B "$b/reflection.py" >"$x/spot"
awk '$4!=$5{exit 1} END{if(NR!=18)exit 1}' "$x/spot"
"$py" -B "$b/exposure.py" --strict >"$x/test"
t=docs/evidence/2026-12-25-canthus
"$py" -B "$t/turn.py" >"$x/turn"
"$py" -B "$t/edge.py" >"$x/edge"
