#!/bin/bash
# Supply the Fan and Coil replay directories, in that order.
set -euo pipefail
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-27-panel
py=.venv/bin/python
"$py" -B "$here/teacher.py" image.jpg
for dir in "$1" "$2"; do
    PYTHONPATH="$dir/$p:$dir" "$py" -B "$here/ownership.py" "$dir/repeat.svg"
done
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
mkdir -p "$w/$p"
cp -r "$1/$p/source" "$w/$p/"
cp -r "$1/scripts" "$w/"
patch --fuzz=0 -p1 -d "$w" <"$here/pull.patch"
export PYTHONPATH="$w/$p:$w"
"$py" -B "$here/ownership.py"
"$py" -B "$here/pull.py"
bash docs/evidence/2026-12-27-fan/verify.sh "$w"
