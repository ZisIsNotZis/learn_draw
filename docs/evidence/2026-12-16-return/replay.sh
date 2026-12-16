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
case ${2:-fold} in
    fold) ;;
    light|shin|bound|axis|rest) patch --batch --fuzz=0 -d "$out" -p1 < "$here/light.patch" ;;
    *) exit 2 ;;
esac
if [[ ${2:-fold} != fold && ${2:-fold} != light ]]; then
    patch --batch --fuzz=0 -d "$out" -p1 < "$here/../2026-12-16-knee/knee.patch"
fi
if [[ ${2:-fold} == bound || ${2:-fold} == axis || ${2:-fold} == rest ]]; then
    patch --batch --fuzz=0 -d "$out" -p1 < "$here/../2026-12-16-knee/bound.patch"
fi
if [[ ${2:-fold} == axis || ${2:-fold} == rest ]]; then
    patch --batch --fuzz=0 -d "$out" -p1 < "$here/../2026-12-16-axis/axis.patch"
fi
if [[ ${2:-fold} == rest ]]; then
    patch --batch --fuzz=0 -d "$out" -p1 < "$here/../2026-12-16-axis/rest.patch"
fi
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
for check in "$here/../2026-12-16-shoulder/contacts.py" "$here/../2026-12-16-gaze/containment.py" "$here/../2026-12-16-wind/proof.py" "$here/../2026-12-16-gesture/proof.py" "$here/proof.py" "$here/../2026-12-16-hand/proof.py" "$here/../2026-12-16-field/proof.py" "$here/../2026-12-16-throat/proof.py" "$hat/proof.py" "$tie/proof.py" "$skirt/proof.py"; do
    PYTHONPATH="$out:$out/$p" "$py" "$check"
done
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log
sha256sum "$p/artwork.svg"
"$py" -m unittest discover -s "$p/tests" -t "$p"
