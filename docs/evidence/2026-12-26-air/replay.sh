#!/usr/bin/env bash
# Run from the project root with an unused destination.
set -euo pipefail
unset PYTHONPATH
mkdir "$1"
r=$(realpath "$1")
q=docs/evidence/2026-12-26-stream
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in liftrim broadbank windward openair; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r/render" "$v"
    z=$r/render/$v
    env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-knee/wind.py "$z" | tee "$r/$v.runs"
    env PYTHONPATH="$z/$p:$z" "$py" -B "$q/bank.py" "$z" | tee "$r/$v.bank"
done
bash docs/evidence/2026-12-26-wind/audit.sh "$r/render" broadbank windward openair
z=$r/render/liftrim
env PYTHONPATH="$z/$p:$z" "$py" -B docs/evidence/2026-12-26-air/check.py "$r/render" | tee "$r/sweep"
env PYTHONPATH="$r/render/liftrim/$p:$r/render/liftrim" "$py" -B docs/evidence/2026-12-26-air/contact.py | tee "$r/contact"
export DRAW_REGION=810,460,214,416
set -- "$r/render" "$r/read" liftrim:1302 broadbank:1311 windward:1312 openair:1313
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
for v in openair windward broadbank; do
    (
        cd "$r/render/$v"
        test ! -e image.jpg
        "$py" -B "$p/source/build_full.py" --out "$r/$v.svg" --report "$r/$v.json"
        cmp "$r/$v.svg" "$p/artwork.svg"
        diff <(tail -n+3 "$r/$v.json") <(tail -n+3 "$p/build-report.json")
    )
done
