#!/usr/bin/env bash
# Run from the repository root with an unused directory.
set -euo pipefail
unset PYTHONPATH
mkdir "$1"
r=$(realpath "$1")
d=docs/evidence/2026-12-26-bank
h=docs/evidence/2026-12-25-headframe
py=$PWD/.venv/bin/python
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for v in veillash lipbank widefold widebank; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r/render" "$v"
    z=$r/render/$v
    env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-temple/bank.py "$z/check1/draft-fullres.png"
    case $v in veillash|widebank)
        env PYTHONPATH="$z/$p:$z" "$py" -B "$d/cross.py" | tee "$r/$v.cross" ;;
    esac
done
export DRAW_REGION=0,610,375,390
set -- "$r/render" "$r/read" veillash:1254 lipbank:1261 widefold:1262 widebank:1263
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
(
    cd "$r/render/lipbank"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$r/rebuilt.svg" --report "$r/rebuilt.json"
    cmp "$r/rebuilt.svg" "$p/artwork.svg"
    diff <(tail -n+3 "$r/rebuilt.json") <(tail -n+3 "$p/build-report.json")
)
