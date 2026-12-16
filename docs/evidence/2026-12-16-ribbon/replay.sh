#!/usr/bin/env bash
# Extract only program sources from the frozen public revision.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../.."
py=$PWD/.venv/bin/python
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir "$1"
out=$(cd "$1" && pwd)
git archive 84b1136f scripts "$p/source" "$p/tests" | tar xf - -C "$out"
skirt=$here/../2026-12-16-long-skirt
for edit in "$skirt/covered.patch" "$skirt/return.patch" "$here/tie.patch"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
cp "$here/ribbon.py" "$out/$p/source/full/"
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
PYTHONPATH="$out:$out/$p" "$py" "$here/proof.py"
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log
sha256sum "$p/artwork.svg"
"$py" -m unittest discover -s "$p/tests" -t "$p"
