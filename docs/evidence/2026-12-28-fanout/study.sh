#!/bin/bash
set -euo pipefail
plate=$(realpath "$1")
lap=$(realpath "$2")
out=$(realpath "$3")
here=docs/evidence/2026-12-28-fanout
prev=docs/evidence/2026-12-28-lap
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
echo "ea940706c20b8e4de1bc34eca36cf3af18f7fc051f2a02029c9c8a50d0362bcc  $lap/91/draft-fullres.png" | sha256sum -c -
stage() {
    local path="$out/$1-dir"
    mkdir -p "$path/$p"
    cp -r "$plate/$p/source" "$path/$p/"
    for f in "$prev/cloth.patch" "$prev/gleam.patch" "$here/pull.patch"; do
        patch -p1 --fuzz=0 -d "$path" <"$f"
    done
    if [[ $1 == fall ]];then patch -p1 --fuzz=0 -d "$path" <"$here/fall.patch"; fi
    export PYTHONPATH="$path/$p:$plate"
    "$py" -B docs/evidence/2026-12-26-facing/clearance.py >"$path/clearance.log"
    bash "$here/probe.sh" "$plate" "$path"
    "$py" -B "$here/joins.py" >"$path/joins.log"
}
render() {
    local path="$out/$1-dir"
    export PYTHONPATH="$path/$p:$plate"
    "$py" -B "$path/$p/source/build_full.py" --out "$out/$2.svg" >"$path/build.log"
    scripts/draw check "$out/$2.svg" --ref image.jpg --pane 1024 --outdir "$out/$2" >"$path/render.log"
}
both() {
    "$1" pull 76 & a=$!
    "$1" fall 23 & b=$!
    fail=0
    for job in "$a" "$b";do wait "$job" || fail=1; done
    if ((fail)); then exit 1; fi
}
mkdir "$out"
both stage
both render
"$py" "$here/bands.py" image.jpg "$lap/91/draft-fullres.png" "$out/76/draft-fullres.png" "$out/23/draft-fullres.png"
cp -r "$out/fall-dir" "$out/cast-dir"
patch -p1 --fuzz=0 -d "$out/cast-dir" <"$here/cast.patch"
export PYTHONPATH="$out/cast-dir/$p:$plate"
"$py" -B docs/evidence/2026-12-27-crease/seams.py >"$out/cast-dir/seams.log"
"$py" -B "$here/joins.py" >"$out/cast-dir/joins.log"
render cast 58
"$py" docs/evidence/2026-12-28-group/waist.py image.jpg "$lap/91/draft-fullres.png" "$out/23/draft-fullres.png" "$out/58/draft-fullres.png"
