#!/usr/bin/env bash
# Check the source geometry in each isolated study.
set -eu
root=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-26-temple
h=docs/evidence/2026-12-25-headframe
py=$PWD/.venv/bin/python
for v in "${@:2}"; do
    x=$root/$v
    export PYTHONPATH="$x/$p:$x"
    "$py" -B "$d/design.py" >"$root/$v.design"
    "$py" -B "$h/support.py" >"$root/$v.support"
    "$py" -B "$d/fit.py" --strict >"$root/$v.fit"
    "$py" -B docs/evidence/2026-12-25-coil/pose.py >"$root/$v.coil"
    case "$v" in
        archbone|earspace) "$py" -B docs/evidence/2026-12-25-cheekturn/joint.py >"$root/$v.joint" ;;
        turnlash|veillash|tuckcurl)
            "$py" -B docs/evidence/2026-12-25-rim/sections.py --joined >"$root/$v.joined"
            "$py" -B docs/evidence/2026-12-25-globe/exposure.py --strict >"$root/$v.visible" ;;
    esac
    echo "$v passed"
done
