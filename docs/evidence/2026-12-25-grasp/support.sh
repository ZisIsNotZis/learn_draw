#!/usr/bin/env bash
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for name in seaglass pair drawcloth broadturn; do
    export PYTHONPATH=$1/$name/$p:$1/$name
    .venv/bin/python -B docs/evidence/2026-12-16-grasp/support.py --strict
    .venv/bin/python -B docs/evidence/2026-12-24-grip/contact.py
done
