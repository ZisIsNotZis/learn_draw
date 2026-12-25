#!/usr/bin/env bash
# Start at the project root with an empty destination.
set -eu
r=$(realpath "$1")
py=$PWD/.venv/bin/python
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
h=docs/evidence/2026-12-25-headframe
d=docs/evidence/2026-12-25-palm
unset PYTHONPATH
for v in hipgrain rollpalm foldthumb cuppalm thenar softgrip; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
    x=$r/$v
    (
        export PYTHONPATH="$x/$p:$x"
        "$py" -B docs/evidence/2026-12-16-grasp/support.py --strict
        "$py" -B docs/evidence/2026-12-24-grip/contact.py
        "$py" -B docs/evidence/2026-12-25-wrist/pen.py
        "$py" -B docs/evidence/2026-12-16-grasp/gaps.py "$x/$p/artwork.svg"
        "$py" -B docs/evidence/2026-12-25-pocket/palm.py "$x/check1/draft-fullres.png"
    )
done
export DRAW_REGION=710,730,240,240
set -- "$r" "$r/plates" hipgrain:1211 rollpalm:1222
bash "$h/pairs.sh" "$@" foldthumb:1223 cuppalm:1224 thenar:1225 softgrip:1226
"$py" "$h/verify.py" "$@" foldthumb:1223 cuppalm:1224
"$py" "$h/verify.py" "$@" thenar:1225 softgrip:1226
"$py" "$d/check.py" "$r"
"$py" "$d/features.py" "$r/hipgrain/check1/draft-fullres.png"
