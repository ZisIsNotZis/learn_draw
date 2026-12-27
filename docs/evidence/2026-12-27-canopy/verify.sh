#!/bin/bash
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
z=$(realpath "$1")
export PYTHONPATH="$z/$p:$z"
py=.venv/bin/python
d=docs/evidence/2026-12-27-canopy
"$py" -B "$d/smoke.py"
"$py" -B docs/evidence/2026-12-26-bank/cross.py >"$z/cross.log" & a=$!
"$py" -B docs/evidence/2026-12-27-bias/proof.py >"$z/bias.log" & b=$!
"$py" -B docs/evidence/2026-12-26-yoke/turn.py >"$z/turn.log" & c=$!
bash docs/evidence/2026-12-26-gesture/pose.sh "$z" >"$z/pose.log" & d=$!
fail=0
for job in "$a" "$b" "$c" "$d"; do wait "$job" || fail=1; done
exit "$fail"
