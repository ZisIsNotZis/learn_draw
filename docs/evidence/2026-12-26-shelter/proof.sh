#!/bin/bash
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
z=$(realpath "$1")
export PYTHONPATH="$z/$p:$z"
py=.venv/bin/python
"$py" -B docs/evidence/2026-12-26-gesture/smoke.py
"$py" -B docs/evidence/2026-12-26-vault/action.py >"$z/action.log" & a=$!
"$py" -B docs/evidence/2026-12-26-poise/fringe.py >"$z/fringe.log" & b=$!
bash docs/evidence/2026-12-26-gesture/pose.sh "$z" >"$z/pose.log" & c=$!
"$py" -B docs/evidence/2026-12-26-yoke/turn.py >"$z/turn.log" & d=$!
fail=0
for job in "$a" "$b" "$c" "$d"; do wait "$job" || fail=1; done
exit "$fail"
