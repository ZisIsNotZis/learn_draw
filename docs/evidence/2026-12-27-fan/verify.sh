#!/bin/bash
set -euo pipefail
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
export PYTHONPATH="$1/$p:$1"
py=.venv/bin/python
base=docs/evidence/2026-12-27
bash "$base-ensemble/verify.sh" "$1" & a=$!
("$py" -B "$base-brace/load.py" && "$py" -B "$base-bearing/hook.py" --strict && "$py" -B "$base-fan/gaps.py") >"$1/grip.log" & b=$!
fail=0
for pid in "$a" "$b"; do wait "$pid" || fail=1; done
exit "$fail"
