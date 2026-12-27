#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-facing
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-shelter/shelter.patch docs/evidence/2026-12-27-register/register.patch docs/evidence/2026-12-27-canopy/canopy.patch)
bash "$m/replay.sh" "$r/canopy" "${patches[@]}" >"$r/canopy.log"
bash docs/evidence/2026-12-27-canopy/verify.sh "$r/canopy"
export PYTHONPATH="$r/canopy/$p:$r/canopy"
.venv/bin/python -B docs/evidence/2026-12-27-register/rim.py
.venv/bin/python -B docs/evidence/2026-12-27-canopy/contact.py
.venv/bin/python docs/evidence/2026-12-27-canopy/cloth.py "$r/canopy/repeat.svg"
.venv/bin/python docs/evidence/2026-12-27-canopy/owners.py "$r/canopy/repeat.svg"
