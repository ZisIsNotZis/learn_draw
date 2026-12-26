#!/bin/bash
# Pass the bound directory from the facing study and a new work directory.
set -euo pipefail
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
e=docs/evidence/2026-12-26-flex
base=$(realpath "$1")
work=$(realpath "$2")
mkdir "$work"
mkdir -p "$work/$p"
cp -r "$base/$p/source" "$work/$p/"
patch -p1 --fuzz=0 -d "$work" <"$e/flex.patch"
export PYTHONPATH="$work/$p:$base"
.venv/bin/python -B "$e/sweep.py"
