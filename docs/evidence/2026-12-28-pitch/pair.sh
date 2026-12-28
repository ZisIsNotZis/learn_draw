#!/bin/bash
# From the worktree root, Frame plate and unused output directory.
set -euo pipefail
plate=$(realpath "$1")
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
dir=docs/evidence/2026-12-28-pitch
mkdir "$out"
mkdir -p "$out/$p"
cp -r "$plate/$p/source" "$out/$p/"
patch --fuzz=0 -p1 -d "$out" < "$dir/pitch.patch"
py=$PWD/.venv/bin/python
export PYTHONPATH="$out/$p:$plate"
run() {
    "$py" -B "$dir/study.py" "$2" "$out/$1.svg" >"$out/$1.info"
    scripts/draw check "$out/$1.svg" --ref image.jpg --pane 1024 --outdir "$out/$1" >"$out/$1.log"
}
(PYTHONPATH="$plate/$p:$plate" run control base) & a=$!
run 61 base & b=$!
run 38 49,12,-2 & c=$!
run 75 49,18,-7 & e=$!
fail=0
for pid in "$a" "$b" "$c" "$e"; do wait "$pid" || fail=1; done
if ((fail)); then exit 1; fi
"$py" "$dir/read.py" "$plate" "$out"
