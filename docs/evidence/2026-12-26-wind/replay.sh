#!/usr/bin/env bash
# Run at the repository root. Regenerate the control as well.
set -euo pipefail
unset PYTHONPATH
mkdir "$1"
r=$(realpath "$1")
w=docs/evidence/2026-12-26-wind
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in drawknee leetail fanend windjoin windbow gust; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r/render" "$v"
    z=$r/render/$v
    env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-knee/wind.py "$z" | tee "$r/$v.runs"
done
bash "$w/audit.sh" "$r/render" leetail fanend windjoin windbow gust
z=$r/render/drawknee
env PYTHONPATH="$z/$p:$z" "$py" -B "$w/flow.py" "$r/render" | tee "$r/flow"
export DRAW_REGION=810,460,214,416
set -- "$r/render" "$r/read" drawknee:1281 leetail:1291 fanend:1292 windjoin:1293
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
set -- "$r/render" "$r/read" drawknee:1281 windbow:1294 fanend:1292 gust:1295
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
for v in windjoin windbow gust; do
    (
        cd "$r/render/$v"
        test ! -e image.jpg
        "$py" -B "$p/source/build_full.py" --out "$r/$v.svg" --report "$r/$v.json"
        cmp "$r/$v.svg" "$p/artwork.svg"
        diff <(tail -n+3 "$r/$v.json") <(tail -n+3 "$p/build-report.json")
    )
done
"$py" -B "$w/ridge.py" "$r/render/windjoin"
z=$r/render/drawknee
env PYTHONPATH="$z/$p:$z" "$py" -B "$w/branch.py"
