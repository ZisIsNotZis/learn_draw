#!/usr/bin/env bash
# Run from the project root with a fresh destination.
set -eu
unset PYTHONPATH
root=$(realpath "$1")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-26-rose
h=docs/evidence/2026-12-25-headframe
py=$PWD/.venv/bin/python
for v in hipgrain plunge pinch cascade forklight; do
    bash docs/evidence/2026-12-25-ear/render.sh "$root" "$v"
done
(
    cd "$root/forklight"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$root/rebuilt.svg" --report "$root/rebuilt.json"
    cmp "$root/rebuilt.svg" "$p/artwork.svg"
    diff <(tail -n+3 "$root/rebuilt.json") <(tail -n+3 "$p/build-report.json")
)
"$py" "$d/verify.py" "$root"
export DRAW_REGION=160,600,480,424
set -- "$root" "$root/plates" hipgrain:1211 plunge:1231
bash "$h/pairs.sh" "$@" pinch:1232 cascade:1233 forklight:1234
"$py" "$h/verify.py" "$@" pinch:1232 cascade:1233
"$py" "$h/verify.py" "$@" cascade:1233 forklight:1234
"$py" "$d/islands.py" "$root/forklight/check1/draft-fullres.png"
