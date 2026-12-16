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
for edit in "$skirt/covered.patch" "$skirt/return.patch" "$here/../2026-12-16-ribbon/tie.patch" "$here/hat.patch"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
cp "$here/../2026-12-16-ribbon/ribbon.py" "$here/hat.py" "$out/$p/source/full/"
case ${2-final} in
  final) patch --batch --fuzz=0 -d "$out" -p1 < "$here/fan.patch" ;;
  first) patch -R --batch --fuzz=0 -d "$out/$p/source/full" -p1 < "$here/mount.patch" ;;
  *) exit 2 ;;
esac
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
if [[ ${2-final} == final ]]; then
    PYTHONPATH="$out:$out/$p" "$py" "$here/proof.py"
else
    PYTHONPATH="$out:$out/$p" "$py" "$here/crossings.py"
fi
PYTHONPATH="$out:$out/$p" "$py" "$here/../2026-12-16-ribbon/proof.py"
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log
sha256sum "$p/artwork.svg"
"$py" -m unittest discover -s "$p/tests" -t "$p"
