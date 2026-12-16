#!/usr/bin/env bash
# Rebuild one isolated intervention against the same, image-free seated figure.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../.."
case ${1-} in
  bow|wrist) variant=$1 ;;
  *) echo 'usage: bash replay.sh bow|wrist NEW_DIRECTORY' >&2; exit 2 ;;
esac
mkdir -- "$2"
out=$(cd "$2" && pwd)
py=$(command -v "${PYTHON:-python3.14}")
py=$(cd "$(dirname "$py")" && pwd)/$(basename "$py")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
git archive 84b1136f17182cee1c4be728324e2616c0677b40 scripts "$p/source" "$p/tests" | tar xf - -C "$out"
patch --fuzz=0 --batch -d "$out" -p1 < .scratch/3966-figure/kept/candidate.patch
patch --fuzz=0 --batch -d "$out" -p1 < "$here/../2026-12-16-$variant/$variant.patch"
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
if [[ "$variant" == bow ]]; then
    PYTHONPATH="$out:$out/$p" "$py" "$here/test_edges.py"
else
    PYTHONPATH="$out:$out/$p" "$py" - <<'PY'
from source.full import figure
parts, _ = figure.arm_parts()
assert parts["A-arm"].grid[-1] == parts["A-hand"].grid[0]
PY
fi
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
"$py" -m unittest discover -s "$p/tests" -t "$p"
sha256sum "$p/artwork.svg"
