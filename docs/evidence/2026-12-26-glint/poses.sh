#!/usr/bin/env bash
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
g=docs/evidence/2026-12-25-globe
for v in forklight lowlight sidelight lowrim; do
    x=$(realpath "$1/$v")
    export PYTHONPATH="$x/$p:$x"
    .venv/bin/python -B "$g/reflection.py" >"$1/$v.rings"
    .venv/bin/python -B "$g/exposure.py" --strict >"$1/$v.visibility"
    echo "$v"
    awk '$5!=72 || NR<=2' "$1/$v.rings"
    cmp "$1/forklight.visibility" "$1/$v.visibility"
done
