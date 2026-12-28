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
q=docs/evidence/2026-12-27-ensemble
for study in tuck/roll sweep/sweep crease/crease wrist/wrist ensemble/ensemble; do
    patches+=("docs/evidence/2026-12-27-$study.patch")
done
patches+=("$q/shadow.patch" docs/evidence/2026-12-27-brace/brace.patch)
patches+=(docs/evidence/2026-12-27-bearing/bearing.patch)
q2=docs/evidence/2026-12-27-acting
patches+=("$q2/acting.patch")
here=docs/evidence/2026-12-27-fan
patches+=("$here/fan.patch")
trial=docs/evidence/2026-12-28-response
patches+=(docs/evidence/2026-12-28-swivel/swivel.patch "$trial/pose.patch")
study=docs/evidence/2026-12-28-return
patches+=("$trial/wrap.patch" "$study/return.patch")
detail=docs/evidence/2026-12-28-canthus
patches+=(docs/evidence/2026-12-28-opening/opening.patch "$detail/gesture.patch")
appose=docs/evidence/2026-12-28-appose
patches+=("$appose/appose.patch")
bash "$m/replay.sh" "$r/plate" "${patches[@]}" >"$r/plate.log"
export PYTHONPATH="$r/plate/$p:$r/plate"
.venv/bin/python -B "$study/pose.py"
bash "$appose/validate.sh" "$r/plate"
.venv/bin/python -B "$appose/control.py" "$r/plate/$p/artwork.svg" "$r/separate.svg"
scripts/draw check "$r/separate.svg" --ref image.jpg --pane 1024 --outdir "$r/separate" >"$r/separate.log"
.venv/bin/python -B "$appose/measure.py" "$r/separate/draft-fullres.png" "$r/plate/check1/draft-fullres.png"
