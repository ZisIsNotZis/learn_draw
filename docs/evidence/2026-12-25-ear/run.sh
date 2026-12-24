#!/usr/bin/env bash
# Rebase the shared ear seam onto the swept cheek.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
j=docs/evidence/2026-12-25-ear
mkdir -p .tmp
x=$(mktemp -d "$PWD/.tmp/ear.XXXXXX")/scene
echo "$x"
bash docs/evidence/2026-12-16-return/replay.sh "$x" softcoil --prepare-only >"${x%/*}/prep.log"
patch -d "$x" -p1 <"$j/ear.patch"
PYTHONPATH=$x/$p:$x .venv/bin/python -B "$j/transport.py" "$@"
