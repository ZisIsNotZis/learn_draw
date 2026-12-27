#!/bin/bash
set -euo pipefail
z=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
export PYTHONPATH="$z/$p:$z:docs/evidence/2026-12-26-facing"
py=.venv/bin/python
"$py" -B docs/evidence/2026-12-26-returning/proof.py >"$z/far.log" & a=$!
"$py" -B docs/evidence/2026-12-26-yoke/support.py >"$z/near.log" & b=$!
bash docs/evidence/2026-12-26-wind/audit.sh "$(dirname "$z")" "$(basename "$z")" & c=$!
(
 "$py" -B docs/evidence/2026-12-27-span/seam.py
 "$py" -B docs/evidence/2026-12-24-tips/cut.py
 "$py" -B docs/evidence/2026-12-16-hand/proof.py
 "$py" -B docs/evidence/2026-12-16-hand/visibility.py
 "$py" -B docs/evidence/2026-12-26-returning/route.py
 "$py" -B docs/evidence/2026-12-25-tails/behind.py .5
) >"$z/seam.log" & d=$!
fail=0
for pid in "$a" "$b" "$c" "$d"; do wait "$pid" || fail=1; done
exit "$fail"
