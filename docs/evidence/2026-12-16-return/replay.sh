#!/usr/bin/env bash
# Build the covered figure, including every earlier attachment correction.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../.."
py=$PWD/.venv/bin/python
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir "$1"
out=$(cd "$1" && pwd)
git archive 84b1136f scripts "$p/source" "$p/tests" | tar xf - -C "$out"
skirt=$here/../2026-12-16-long-skirt
tie=$here/../2026-12-16-ribbon
hat=$here/../2026-12-16-hat
for edit in "$skirt/covered.patch" "$skirt/return.patch" "$tie/tie.patch" "$hat/hat.patch" "$hat/fan.patch" "$here/../2026-12-16-gaze/gaze.patch" "$here/../2026-12-16-locks/locks.patch" "$here/../2026-12-16-hand/behind.patch" "$here/../2026-12-16-hand/turn.patch" "$here/../2026-12-16-field/swell.patch" "$here/../2026-12-16-field/curl.patch" "$here/../2026-12-16-throat/throat.patch" "$here/../2026-12-16-throat/tones.patch"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
cp "$tie/ribbon.py" "$hat/hat.py" "$out/$p/source/full/"
for edit in "$here/../2026-12-16-knot/crease.patch" "$here/../2026-12-16-knot/cinch.patch" "$here/../2026-12-16-shoulder/shoulder.patch" "$here/../2026-12-16-wind/gust.patch" "$here/../2026-12-16-wind/sweep.patch" "$here/../2026-12-16-wind/dome.patch" "$here/../2026-12-16-gesture/gesture.patch" "$here/../2026-12-16-gesture/placket.patch" "$here/../2026-12-16-gesture/profile.patch" "$here/fold.patch"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
# A named route ends at one experiment. The two arm studies branch at axis.
knee=$here/../2026-12-16-knee
axis=$here/../2026-12-16-axis
flank=$here/../2026-12-16-flank
route=( "$here/light.patch" "$knee/knee.patch" "$knee/bound.patch" "$axis/axis.patch" )
case ${2:-fold} in
    fold) route=() ;;
    light) route=("${route[@]:0:1}") ;;
    shin) route=("${route[@]:0:2}") ;;
    bound) route=("${route[@]:0:3}") ;;
    axis) ;;
    rest) route+=("$axis/rest.patch") ;;
    flank) route+=("$flank/flank.patch") ;;
    swept) route+=("$flank/flank.patch" "$here/../2026-12-16-fringe/swept.patch") ;;
    brow) route+=("$flank/flank.patch" "$here/../2026-12-16-fringe/swept.patch" "$here/../2026-12-16-fringe/brow.patch") ;;
    skull|day|train|shade) route+=("$flank/flank.patch" "$here/../2026-12-16-fringe/swept.patch" "$here/../2026-12-16-fringe/brow.patch" "$here/../2026-12-16-skull/skull.patch") ;;
    *) exit 2 ;;
esac
if [[ ${2:-fold} == day || ${2:-fold} == train || ${2:-fold} == shade ]]; then route+=("$here/../2026-12-16-skull/day.patch"); fi
if [[ ${2:-fold} == train || ${2:-fold} == shade ]]; then route+=("$here/../2026-12-16-train/train.patch"); fi
if [[ ${2:-fold} == shade ]]; then route+=("$here/../2026-12-16-train/shade.patch"); fi
for edit in "${route[@]}"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
for check in "$here/../2026-12-16-shoulder/contacts.py" "$here/../2026-12-16-gaze/containment.py" "$here/../2026-12-16-wind/proof.py" "$here/../2026-12-16-gesture/proof.py" "$here/proof.py" "$here/../2026-12-16-hand/proof.py" "$here/../2026-12-16-field/proof.py" "$here/../2026-12-16-throat/proof.py" "$hat/proof.py" "$tie/proof.py" "$skirt/proof.py"; do
    PYTHONPATH="$out:$out/$p" "$py" "$check"
done
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log
sha256sum "$p/artwork.svg"
"$py" -m unittest discover -s "$p/tests" -t "$p"
