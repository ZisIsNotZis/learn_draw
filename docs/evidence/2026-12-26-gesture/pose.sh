#!/usr/bin/env bash
# Verify expression geometry and attached locks through independent turns.
set -euo pipefail
d=docs/evidence/2026-12-26-temple
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
z=$(realpath "$1")
py=$PWD/.venv/bin/python
export PYTHONPATH="$z/$p:$z"
"$py" -B "$d/fit.py" --strict
"$py" -B docs/evidence/2026-12-25-globe/reflection.py
"$py" -B docs/evidence/2026-12-25-globe/exposure.py --strict
"$py" -B docs/evidence/2026-12-25-rim/sections.py --joined
bash docs/evidence/2026-12-26-wind/audit.sh "$(dirname "$z")" "$(basename "$z")"
