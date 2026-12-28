#!/bin/bash
# Use a staged plate after applying wrap.patch.
set -euo pipefail
d=docs/evidence/2026-12-28-response
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
export PYTHONPATH="$1/$p:$1"
bash docs/evidence/2026-12-27-fan/verify.sh "$1" & a=$!
.venv/bin/python -B "$d/path.py" & b=$!
fail=0
for pid in "$a" "$b"; do wait "$pid" || fail=1; done
exit "$fail"
