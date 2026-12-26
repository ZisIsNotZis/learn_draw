#!/usr/bin/env bash
# Run at the project root, with a fresh destination.
set -eu
unset PYTHONPATH
root=$(realpath "$1")
d=docs/evidence/2026-12-26-temple
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
variants=(forklight archbone earcurl earspace veillash turnlash tuckcurl)
for v in "${variants[@]}"; do
    bash docs/evidence/2026-12-25-ear/render.sh "$root" "$v"
done
bash "$d/negative.sh" "$root"
bash "$d/check.sh" "$root" "${variants[@]}"
"$py" "$d/sections.py" "$root" "${variants[@]}"
export DRAW_REGION=560,170,300,270
set -- "$root" "$root/plates"
bash "$h/pairs.sh" "$@" forklight:1234 archbone:1251 earcurl:1252 earspace:1253 veillash:1254 turnlash:1255 tuckcurl:1256
"$py" "$h/verify.py" "$@" forklight:1234 archbone:1251 earcurl:1252 earspace:1253
"$py" "$h/verify.py" "$@" archbone:1251 earspace:1253 veillash:1254 turnlash:1255
"$py" "$h/verify.py" "$@" forklight:1234 veillash:1254 turnlash:1255 tuckcurl:1256
for v in veillash tuckcurl; do
    (
        cd "$root/$v"
        test ! -e image.jpg
        "$py" -B "$p/source/build_full.py" --out "$root/$v.svg" --report "$root/$v.json"
        cmp "$root/$v.svg" "$p/artwork.svg"
        diff <(tail -n+3 "$root/$v.json") <(tail -n+3 "$p/build-report.json")
    )
    (
        export PYTHONPATH="$root/$v/$p:$root/$v"
        "$py" -B docs/evidence/2026-12-24-prism/edge.py
        "$py" -B docs/evidence/2026-12-24-grip/contact.py
        "$py" -B "$d/bank.py" "$root/$v/check1/draft-fullres.png"
    )
done
