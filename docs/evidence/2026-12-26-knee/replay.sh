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
for v in boundhem drawknee looseturn kneesweep; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r/render" "$v"
    z=$r/render/$v
    case $v in drawknee|looseturn|kneesweep)
        env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-bank/cross.py | tee "$r/$v.cross" ;;
    esac
done
z=$r/render/boundhem
env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-knee/rail.py "$r/render" | tee "$r/rail"
"$py" -B "$d/sections.py" "$r/render" boundhem drawknee looseturn kneesweep
"$py" -B "$d/rise.py" "$r/render" boundhem drawknee looseturn kneesweep
"$py" -B docs/evidence/2026-12-26-knee/tip.py "$r/render" boundhem drawknee looseturn kneesweep
export DRAW_REGION=0,694,455,330
set -- "$r/render" "$r/read" boundhem:1273 drawknee:1281 looseturn:1282 kneesweep:1283
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
for v in drawknee kneesweep; do
(
    cd "$r/render/$v"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$r/$v.svg" --report "$r/$v.json"
    cmp "$r/$v.svg" "$p/artwork.svg"
    diff <(tail -n+3 "$r/$v.json") <(tail -n+3 "$p/build-report.json")
)
done
z=$r/render/drawknee
env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-knee/wind.py "$z"
