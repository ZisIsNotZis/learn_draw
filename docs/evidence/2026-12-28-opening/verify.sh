#!/bin/bash
# Supply an isolated Return plate and a fresh directory.
set -euo pipefail
d=docs/evidence/2026-12-28-opening
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
before=$(realpath "$1")
mkdir "$2"
z=$(realpath "$2")
mkdir -p "$z/$p"
cp -r "$before/$p/source" "$z/$p/"
cp -r "$before/scripts" "$z/"
patch -p1 -d "$z" --fuzz=0 <"$d/opening.patch"
export PYTHONPATH="$z/$p:$z"
test ! -e "$z/image.jpg"
(cd "$z"; "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log) & a=$!
"$py" -B "$d/comb.py" >"$z/comb.log" & b=$!
bash docs/evidence/2026-12-26-wind/audit.sh "$(dirname "$z")" "$(basename "$z")" & c=$!
failed=0
for id in "$a" "$b" "$c"; do wait "$id" || failed=1; done
test "$failed" = 0
for name in before z; do
    "$py" -B docs/evidence/2026-12-28-whole/eyes.py "${!name}/$p/artwork.svg" | tail -n +2 >"$z/$name.eyes"
    test -s "$z/$name.eyes"
done
diff -u "$z/before.eyes" "$z/z.eyes"
