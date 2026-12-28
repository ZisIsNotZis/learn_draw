#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
fan=$(realpath "$2")
out=$(realpath "$3")
here=docs/evidence/2026-12-28-roll
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
echo "31af8b3260cf1a10e0015c527680a108db3adfab5092a043843f4ba57362d9e8  $fan/23/draft-fullres.png" | sha256sum -c -
echo "36f0d91e40b459da3e033a7505259c12f9196121c7e9cb12086ec9597d3ea7a1  $fan/fall-dir/$p/source/full/figure.py" | sha256sum -c -
mkdir "$out"
mkdir -p "$out/work/$p"
cp -r "$fan/fall-dir/$p/source" "$out/work/$p/"
patch --fuzz=0 -p1 -d "$out/work" <"$here/roll.patch"
export PYTHONPATH="$out/work/$p:$plate"
"$py" -B "$here/section.py" >"$out/course.log"
bash docs/evidence/2026-12-28-thigh/check.sh "$plate" "$out/work"
"$py" -B "$out/work/$p/source/build_full.py" --out "$out/67.svg" >"$out/build.log"
scripts/draw check "$out/67.svg" --ref image.jpg --pane 1024 --outdir "$out/67" >"$out/check.log"
"$py" "$here/observe.py" "$fan" "$out"
mkdir -p "$out/band/$p"
cp -r "$out/work/$p/source" "$out/band/$p/"
patch --fuzz=0 -p1 -d "$out/band" <"$here/band.patch"
export PYTHONPATH="$out/band/$p:$plate"
"$py" -B "$here/section.py" >"$out/band.log"
bash docs/evidence/2026-12-28-thigh/check.sh "$plate" "$out/band"
"$py" -B "$out/band/$p/source/build_full.py" --out "$out/14.svg" >"$out/band-build.log"
scripts/draw check "$out/14.svg" --ref image.jpg --pane 1024 --outdir "$out/14" >"$out/14.log"
"$py" "$here/observe.py" "$fan" "$out" 14
"$py" "$here/pair.py" "$out"
"$py" "$here/contrast.py" "$out"
"$py" -B docs/evidence/2026-12-28-pen/audit.py "$out/14.svg" "$out/14/draft-fullres.png"
