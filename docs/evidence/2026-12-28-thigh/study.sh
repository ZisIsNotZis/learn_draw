#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
fan=$(realpath "$2")
out=$(realpath "$3")
here=docs/evidence/2026-12-28-thigh
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
echo "31af8b3260cf1a10e0015c527680a108db3adfab5092a043843f4ba57362d9e8  $fan/23/draft-fullres.png" | sha256sum -c -
echo "36f0d91e40b459da3e033a7505259c12f9196121c7e9cb12086ec9597d3ea7a1  $fan/fall-dir/$p/source/full/figure.py" | sha256sum -c -
stage() {
    local path="$out/$1-dir"
    mkdir -p "$path/$p"
    cp -r "$fan/fall-dir/$p/source" "$path/$p/"
    patch -p1 --fuzz=0 -d "$path" <"$here/arch.patch"
    if [[ $1 == tone ]];then patch -p1 --fuzz=0 -d "$path" <"$here/tone.patch"; fi
    export PYTHONPATH="$path/$p:$plate"
    "$py" -B "$here/inspect_load.py"
    bash "$here/check.sh" "$plate" "$path"
}
render() {
    local path="$out/$1-dir"
    export PYTHONPATH="$path/$p:$plate"
    "$py" -B "$path/$p/source/build_full.py" --out "$out/$2.svg" >"$path/build.log"
    scripts/draw check "$out/$2.svg" --ref image.jpg --pane 1024 --outdir "$out/$2" >"$path/render.log"
}
both() {
    "$1" arch 39 & a=$!
    "$1" tone 84 & b=$!
    fail=0
    for job in "$a" "$b";do wait "$job" || fail=1; done
    if ((fail)); then exit 1; fi
}
mkdir "$out"
both stage
both render
"$py" "$here/footprint.py" "$fan" "$out"
