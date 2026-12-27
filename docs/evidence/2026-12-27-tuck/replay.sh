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
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" docs/evidence/2026-12-26-rake/cap.patch docs/evidence/2026-12-26-pivot/turn.patch docs/evidence/2026-12-26-flow/load.patch docs/evidence/2026-12-26-flow/split.patch "$d/fold.patch" "$d/bound.patch" docs/evidence/2026-12-26-fork/rear.patch docs/evidence/2026-12-26-fork/fork.patch docs/evidence/2026-12-26-shelter/shelter.patch docs/evidence/2026-12-27-register/register.patch docs/evidence/2026-12-27-canopy/canopy.patch docs/evidence/2026-12-27-corner/return.patch docs/evidence/2026-12-27-arch/arch.patch docs/evidence/2026-12-27-span/span.patch docs/evidence/2026-12-27-look/look.patch docs/evidence/2026-12-27-tuck/tuck.patch)
if [[ ${2:-} == roll ]]; then patches+=(docs/evidence/2026-12-27-tuck/roll.patch); fi
bash "$m/replay.sh" "$r/tuck" "${patches[@]}" >"$r/tuck.log"
export PYTHONPATH="$r/tuck/$p:$r/tuck"
.venv/bin/python -B docs/evidence/2026-12-27-tuck/check.py
.venv/bin/python -B docs/evidence/2026-12-27-tuck/section.py
.venv/bin/python docs/evidence/2026-12-27-sweep/opening.py image.jpg "$r/tuck/check1/draft-fullres.png"
.venv/bin/python docs/evidence/2026-12-27-tuck/tail.py image.jpg "$r/tuck/check1/draft-fullres.png"
