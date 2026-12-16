#!/usr/bin/env bash
# Rebuild one isolated intervention against the same, image-free seated figure.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../.."
case ${1-} in
  bow|turn|tie|fit|wrist) variant=$1 ;;
  *) echo 'usage: bash replay.sh bow|turn|tie|fit|wrist NEW_DIRECTORY' >&2; exit 2 ;;
esac
mkdir -- "$2"
out=$(cd "$2" && pwd)
py=$(command -v "${PYTHON:-python3.14}")
py=$(cd "$(dirname "$py")" && pwd)/$(basename "$py")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
git archive 84b1136f17182cee1c4be728324e2616c0677b40 scripts "$p/source" "$p/tests" | tar xf - -C "$out"
patch --fuzz=0 --batch -d "$out" -p1 < .scratch/3966-figure/kept/candidate.patch
apply_study() {
    patch --fuzz=0 --batch -d "$out" -p1 < "$1"
}
case "$variant" in
  wrist) apply_study "$here/../2026-12-16-wrist/wrist.patch" ;;
  bow) apply_study "$here/bow.patch" ;;
  turn|tie|fit)
    apply_study "$here/bow.patch"
    apply_study "$here/turn.patch"
    if [[ "$variant" != turn ]]; then
        apply_study "$here/tie.patch"
    fi
    if [[ "$variant" == fit ]]; then
        apply_study "$here/fit.patch"
    fi
    ;;
esac
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
if [[ "$variant" == fit ]]; then
    PYTHONPATH="$out:$out/$p" "$py" "$here/test_tie.py" --fit
elif [[ "$variant" == tie ]]; then
    PYTHONPATH="$out:$out/$p" "$py" "$here/test_tie.py"
fi
if [[ "$variant" != bow && "$variant" != wrist ]]; then
    PYTHONPATH="$out:$out/$p" "$py" "$here/test_turn.py"
fi
if [[ "$variant" != wrist ]]; then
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
