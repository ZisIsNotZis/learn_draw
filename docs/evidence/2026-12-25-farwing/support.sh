#!/usr/bin/env bash
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
d=docs/evidence/2026-12-25-tails
i=docs/evidence/2026-12-25-farwing
for v in seaglass waistwing openfall openwing; do
    echo "$v"
    export PYTHONPATH="$1/$v/$p:$1/$v"
    if [[ $v == seaglass ]]; then
        "$py" -B "$d/rails.py" "$1/ref" save
    else
        "$py" -B "$d/rails.py" "$1/ref"
    fi
    if [[ $v == *wing ]]; then "$py" -B "$i/proof.py"; fi
    "$py" -B "$d/behind.py" .5
done
