#!/usr/bin/env bash
# The broader opening needs its supporting temple even when hair would hide it.
set -eu
r=$(realpath "$1")
x=$r/unsupported
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-26-temple
mkdir -p "$x/$p"
cp -r "$r/forklight/$p/source" "$x/$p/"
patch -p1 -d "$x" <"$d/turnlash.patch"
PYTHONPATH="$x/$p:$r/forklight" .venv/bin/python -B "$d/fit.py" >"$r/unsupported.fit"
test "$(grep -c "'lash'" "$r/unsupported.fit")" = 9
