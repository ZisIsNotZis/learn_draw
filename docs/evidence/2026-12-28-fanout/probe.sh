#!/bin/bash
set -euo pipefail
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
export PYTHONPATH="$2/$p:$1"
check() {
 .venv/bin/python -B "docs/evidence/2026-12-$1.py" --strict >"$2/${1##*/}.log"
}
(check 27-bias/proof "$2"; check 26-facing/tiling "$2"; check 27-crease/seams "$2") & a=$!
(check 26-bank/cross "$2"; check 24-grip/contact "$2"; check 16-grasp/support "$2") & b=$!
(check 26-gesture/smoke "$2"; check 27-tuck/check "$2") & c=$!
fail=0
for job in "$a" "$b" "$c"; do wait "$job" || fail=1; done
exit "$fail"
