#!/bin/bash
set -euo pipefail
z=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-28-appose
py=$PWD/.venv/bin/python
export PYTHONPATH="$z/$p:$z"
"$py" -B "$d/check.py" >"$z/contact.log" & a=$!
"$py" -B docs/evidence/2026-12-27-bearing/hook.py --strict >"$z/hook.log" & b=$!
"$py" -B docs/evidence/2026-12-27-brace/load.py >"$z/load.log" & c=$!
"$py" -B docs/evidence/2026-12-28-response/path.py >"$z/action.log" & e=$!
fail=0
for id in "$a" "$b" "$c" "$e"; do wait "$id" || fail=1; done
exit "$fail"
