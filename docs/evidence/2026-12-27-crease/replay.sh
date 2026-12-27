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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-shelter/shelter.patch docs/evidence/2026-12-27-register/register.patch docs/evidence/2026-12-27-canopy/canopy.patch docs/evidence/2026-12-27-corner/return.patch docs/evidence/2026-12-27-arch/arch.patch docs/evidence/2026-12-27-span/span.patch docs/evidence/2026-12-27-look/look.patch docs/evidence/2026-12-27-crease/crease.patch)
bash "$m/replay.sh" "$r/crease" "${patches[@]}" >"$r/crease.log"
export PYTHONPATH=$r/crease/$p:$r/crease
for study in 27-crease/seams 26-facing/clearance 27-bias/proof 26-bank/cross 27-crease/course; do
    .venv/bin/python -B docs/evidence/2026-12-$study.py
done
.venv/bin/python docs/evidence/2026-12-27-crease/lap.py image.jpg "$r/crease/check1/draft-fullres.png"
