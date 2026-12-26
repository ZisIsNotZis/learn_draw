#!/usr/bin/env bash
# Run from the repository root with an unused directory.
set -euo pipefail
unset PYTHONPATH
mkdir "$1"
r=$(realpath "$1")
d=docs/evidence/2026-12-26-turn
h=docs/evidence/2026-12-25-headframe
py=$PWD/.venv/bin/python
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for v in lipbank gatherhem doublehem boundhem; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r/render" "$v"
    z=$r/render/$v
    case $v in gatherhem|boundhem)
        env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-bank/cross.py | tee "$r/$v.cross" ;;
    esac
done
"$py" -B "$d/sections.py" "$r/render" lipbank gatherhem doublehem boundhem
"$py" -B "$d/rise.py" "$r/render" lipbank gatherhem doublehem boundhem
export DRAW_REGION=0,760,340,264
set -- "$r/render" "$r/read" lipbank:1261 gatherhem:1271 doublehem:1272 boundhem:1273
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
(
    cd "$r/render/boundhem"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$r/rebuilt.svg" --report "$r/rebuilt.json"
    cmp "$r/rebuilt.svg" "$p/artwork.svg"
    diff <(tail -n+3 "$r/rebuilt.json") <(tail -n+3 "$p/build-report.json")
)
