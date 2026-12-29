#!/bin/bash
set -euo pipefail
out=$1
py=.venv/bin/python
for test in 27-tide/sweep 28-current/banks 29-canopy/fan 29-canopy/contact 29-comb/outline 29-fork/check 29-hinge/joint 29-sailor/fit 29-facet/rim 29-attention/roof 29-fork/arm 29-crosswind/seams 29-sash/fit 28-response/path; do
    "$py" -B "docs/evidence/2026-12-$test.py" >"$out/${test/\//-}.txt"
done
bash docs/evidence/2026-12-29-crescent/check.sh "$out"
