#!/usr/bin/env bash
# From the worktree root with a fresh destination.
set -eu
unset PYTHONPATH
root=$(realpath "$1")
d=docs/evidence/2026-12-26-glint
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in forklight lowlight sidelight lowrim twolights; do
    bash docs/evidence/2026-12-25-ear/render.sh "$root" "$v"
done
bash "$d/poses.sh" "$root"
(
    x="$root/twolights"
    export PYTHONPATH="$x/$p:$x"
    "$py" -B "$d/returns.py"
    "$py" -B docs/evidence/2026-12-25-globe/exposure.py --strict >"$root/twolights.visibility"
    cmp "$root"/{forklight,twolights}.visibility
)
"$py" "$d/verify.py" "$root"
export DRAW_REGION=570,170,240,240
set -- "$root" "$root/plates" forklight:1234 lowlight:1241
bash "$h/pairs.sh" "$@" sidelight:1242 lowrim:1243 twolights:1244
"$py" "$h/verify.py" "$@" sidelight:1242 lowrim:1243
"$py" "$h/verify.py" "$@" lowrim:1243 twolights:1244
"$py" "$d/windows.py" "$root/plates" 1234 1241 1242 1243 1244
x=$root/forklight
export PYTHONPATH="$x/$p:$x"
"$py" -B "$d/corner.py" "$x/check1/draft-fullres.png"
sed -e 's/285,305,325,345,365,520/260,264,268,275,285,295/' \
    -e 's/range(650,1024)/range(750,795)/' -e 's/if name.startswith.*/if name:/' \
    "$h/edge.py" >"$root/edge.py"
"$py" -B "$root/edge.py"
