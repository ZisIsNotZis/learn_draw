#!/bin/bash
# Supply the reconstituted Fan directory. Keep its sources intact.
set -euo pipefail
d=docs/evidence/2026-12-28-reach
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
z=$(realpath "$1")
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
mkdir -p "$w/$p"
cp -r "$z/$p/source" "$w/$p/"
patch --fuzz=0 -p1 -d "$w" < "$d/reach.patch"
for dir in "$z" "$w"; do
    PYTHONPATH="$dir/$p:$z" .venv/bin/python -B "$d/contact.py"
done
