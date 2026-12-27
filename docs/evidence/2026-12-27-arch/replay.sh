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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-shelter/shelter.patch docs/evidence/2026-12-27-register/register.patch docs/evidence/2026-12-27-canopy/canopy.patch docs/evidence/2026-12-27-corner/return.patch docs/evidence/2026-12-27-arch/arch.patch)
bash "$m/replay.sh" "$r/arch" "${patches[@]}" >"$r/arch.log"
export PYTHONPATH="$r/arch/$p:$r/arch"
.venv/bin/python -B docs/evidence/2026-12-16-hand/proof.py
.venv/bin/python -B docs/evidence/2026-12-27-corner/probe.py
.venv/bin/python -B docs/evidence/2026-12-27-corner/reach.py "$r/arch/repeat.svg"
bash "$m/pose.sh" "$r/arch"
.venv/bin/python docs/evidence/2026-12-27-arch/owners.py "$r/arch/repeat.svg"
