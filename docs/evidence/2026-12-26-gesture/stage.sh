#!/usr/bin/env bash
# Assemble from named Python modules. No previous experiment or teacher needed.
set -euo pipefail
m=docs/evidence/2026-12-26-gesture
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir "$1"
mkdir -p "$1/$p"
cp -r "$p/source" "$p/tests" "$1/$p/"
cp -r "$m/source/." "$1/$p/source/"
mkdir "$1/scripts"
cp scripts/*.py "$1/scripts/"
find "$1" -name __pycache__ -type d -prune -exec rm -r {} +
