#!/bin/bash
set -euo pipefail
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
export PYTHONPATH="$2/$p:$1"
fan=docs/evidence/2026-12-28-fanout
.venv/bin/python -B docs/evidence/2026-12-26-facing/clearance.py >"$2/clearance.log" & a=$!
.venv/bin/python -B "$fan/joins.py" >"$2/joins.log" & b=$!
bash "$fan/probe.sh" "$1" "$2" & c=$!
fail=0
for job in "$a" "$b" "$c"; do wait "$job" || fail=1; done
exit "$fail"
