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
join=docs/evidence/2026-12-28-join
current=docs/evidence/2026-12-28-current
patches+=("$current/current.patch" "$join/join.patch")
silk=docs/evidence/2026-12-28-selvedge
patches+=("$silk/silk.patch")
thread=docs/evidence/2026-12-28-thread
patches+=("$thread/thread.patch")
frame=docs/evidence/2026-12-28-frame
patches+=("$frame/frame.patch")
here=docs/evidence/2026-12-28-pitch
patches+=("$here/pitch.patch" "$here/facet.patch")
chord=docs/evidence/2026-12-28-chord
patches+=("$chord/chord.patch" "$chord/lip.patch" "$chord/flow.patch")
bash "$m/replay.sh" "$r/plate" "${patches[@]}" >"$r/plate.log"
export PYTHONPATH="$r/plate/$p:$r/plate"
.venv/bin/python -B "$study/pose.py"
bash "$trial/verify.sh" "$r/plate"
.venv/bin/python -B "$current/banks.py"
.venv/bin/python -B docs/evidence/2026-12-27-tide/sweep.py
.venv/bin/python -B "$join/openings.py" image.jpg "$r/plate/check1/draft-fullres.png"
.venv/bin/python -B docs/evidence/2026-12-16-ribbon/proof.py
.venv/bin/python -B "$silk/turn.py"
.venv/bin/python -B docs/evidence/2026-12-25-tails/turn.py image.jpg "$r/plate/check1/draft-fullres.png"
.venv/bin/python -B "$thread/planes.py"
.venv/bin/python -B "$thread/slice.py" >"$r/widths.txt"
.venv/bin/python -B "$thread/check.py" "$r/widths.txt" "$r/plate/repeat.svg"
.venv/bin/python -B docs/evidence/2026-12-27-panel/ownership.py "$r/plate/repeat.svg"
.venv/bin/python -B "$here/facets.py" "$r/plate/repeat.svg"
.venv/bin/python -B docs/evidence/2026-12-24-wave/arc.py
.venv/bin/python -B "$here/validate.py" --strict
.venv/bin/python -B "$chord/flow.py" image.jpg "$r/plate/check1/draft-fullres.png"
