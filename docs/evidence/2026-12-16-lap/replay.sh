#!/usr/bin/env bash
# Export just the figure program. Rendering never has access to reference plates here.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../.."
py=${PYTHON:-$PWD/.venv/bin/python}
py=$(cd "$(dirname "$(command -v "$py")")" && pwd)/$(basename "$py")
case ${1-} in hang|hem|ink|surface) ;; *) echo "usage: bash replay.sh hang|hem|ink|surface NEW_DIR" >&2; exit 2 ;; esac
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir "$2"
out=$(cd "$2" && pwd)
git archive 84b1136f scripts "$p/source" "$p/tests" | tar xf - -C "$out"
patch --batch --fuzz=0 -d "$out" -p1 < .scratch/3966-figure/kept/candidate.patch
if [[ $1 == ink ]]; then patch --batch --fuzz=0 -d "$out" -p1 < "$here/hem.patch"; fi
patch --batch --fuzz=0 -d "$out" -p1 < "$here/$1.patch"
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
if [[ $1 == surface ]]; then
    PYTHONPATH="$out:$out/$p" "$py" "$here/check_surface.py"
else
    PYTHONPATH="$out:$out/$p" "$py" "$here/check_contours.py"
fi
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log
"$py" "$here/sections.py" "$p/artwork.svg" > sections.txt
sha256sum "$p/artwork.svg"
"$py" -m unittest discover -s "$p/tests" -t "$p"
