#!/bin/bash
set -euo pipefail
out=$1
for test in 26-facing/clearance 28-fanout/joins 27-bias/proof 26-facing/tiling 27-crease/seams 26-bank/cross 24-grip/contact 16-grasp/support 26-gesture/smoke 28-roll/section 29-sash/fit 29-fork/arm; do
    .venv/bin/python -B "docs/evidence/2026-12-$test.py" --strict >"$out/${test/\//-}.log"
done
