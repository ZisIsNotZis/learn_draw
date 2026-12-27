#!/bin/bash
set -euo pipefail
z=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
export PYTHONPATH="$z/$p:$z"
run() {
    local study=$1
    shift
    .venv/bin/python -B "docs/evidence/2026-12-$study.py" "$@" >"$z/${study//\//-}.log"
}
(run 27-ensemble/join; run 27-sweep/turn; run 27-look/action; run 26-temple/fit --strict; run 25-rim/sections --joined) & a=$!
(run 27-tuck/check; run 27-bias/proof; run 27-crease/seams; run 26-facing/clearance; run 26-bank/cross) & b=$!
(run 25-globe/reflection; run 25-globe/exposure --strict; run 26-poise/fringe) & c=$!
bash docs/evidence/2026-12-27-span/verify.sh "$z" & d=$!
fail=0
for id in "$a" "$b" "$c" "$d"; do wait "$id" || fail=1; done
exit "$fail"
