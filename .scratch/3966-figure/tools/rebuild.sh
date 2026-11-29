#!/usr/bin/env bash
# bash tools/rebuild.sh kept|trial REPO PYTHON NEW_OUTPUT_DIR
#
# Rebuild one artwork of this slice from the pinned public commit plus a patch carried
# here. Only `scripts/`, the figure package's `source/` and its `tests/` come out of
# Git; no reference image is read. NEW_OUTPUT_DIR must not exist yet.
#
#   kept   the delivered picture: SVG, PNG and report all ship, all compared byte for byte
#   trial  the one trial that was not adopted: only its PNG ships; the SVG it came from is
#          checked against its recorded hash instead
set -euo pipefail
if (($# != 4)); then
    printf 'Usage: bash %s kept|trial REPO PYTHON NEW_OUTPUT_DIR\n' "$0" >&2
    exit 2
fi
case "$1" in
    kept)  PATCH=candidate.patch
           SVG_CMP=kept/artwork.svg
           WANT_SVG=c10f69d4c0c54e265d9e5a02a4c9aade4770b61ddf7db30917b6d58f4ed7efb2
           WANT_PNG=5ecff2cb6f394974d0f7cdce02d2c83e7a5c17ade41930e8dec7c08c76597127 ;;
    trial) PATCH=candidate.patch
           SVG_CMP=
           WANT_SVG=1f99bf32d44e70f556a0112b082d56c853e407b01660b0f082c0cf08d024be33
           WANT_PNG=4f23d63521d797ab9284f3b9c68afeb7f491dc35e8ac2e780ebd49f5d21d6e52 ;;
    *)     echo 'first argument must be kept or trial' >&2; exit 2 ;;
esac
SLICE=$(cd -- "$(dirname -- "$0")/.." && pwd -P)
KIT="$SLICE/$1"
REPO=$(cd -- "$2" && pwd -P)
PY=$3
[[ "$PY" = /* && -x "$PY" ]] || { echo 'PYTHON must be an absolute executable path' >&2; exit 2; }
# Byte identity is promised for CPython 3.14 only, but 3.12 and 3.13 are observed to reproduce
# the same bytes. Below 3.12 the SVG differs for a reason nobody has isolated, so stop with that
# reason instead of letting the cmp below look like an artwork mismatch.
"$PY" -B -c 'import sys
major, minor = sys.version_info[:2]
if major == 3 and minor == 14:
    print("python", sys.version.split()[0], "- promised combination for byte identity")
elif major == 3 and minor >= 12:
    print("python", sys.version.split()[0], "- observed to reproduce the same bytes; not a promised combination")
else:
    sys.exit(3)' || {
    echo "PYTHON must be CPython 3.12+ (3.14 is the promised combination); got $("$PY" -V 2>&1)" >&2
    echo 'Below 3.12 the SVG differs and this script would report a mismatch that is not the artwork. See README §环境边界.' >&2
    exit 3
}
PIN=84b1136f17182cee1c4be728324e2616c0677b40
PKG=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
[[ -e "$4" ]] && { echo "output must not exist: $4" >&2; exit 2; }
# A fresh checkout has no .tmp/, so make missing parents; $4 itself must be new.
mkdir -p -- "$4"
OUT=$(cd -- "$4" && pwd -P)

export PYTHONNOUSERSITE=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
unset PYTHONPATH
"$PY" -B -c 'import sys, numpy; print("python", sys.version.split()[0], "numpy", numpy.__version__)'

# A private scratch tree: the pinned sources, then this slice's patch, nothing else.
mkdir -- "$OUT/input"
git -C "$REPO" archive "$PIN" scripts "$PKG/source" "$PKG/tests" | tar -xf - -C "$OUT/input"
cd "$OUT/input"
test -z "$(find . \( -type l -o -iname '*.svg' -o -iname '*.jpg' -o -iname '*.jpeg' \
    -o -iname '*.png' -o -iname '*.webp' \) -print -quit)" \
    || { echo 'the pinned sources must ship no image' >&2; exit 1; }
patch --batch --forward --fuzz=0 -p1 < "$KIT/$PATCH"

"$PY" -B "$PKG/source/build_full.py" --out "$OUT/artwork.svg" --report "$OUT/build-report.json"
"$PY" -B "$SLICE/tools/raster_cpu.py" "$OUT/artwork.svg" "$OUT/artwork.png"

# The inherited report test looks beside its own source, not in the requested output.
cp "$OUT/"{artwork.svg,build-report.json} "$PKG/"
"$PY" -B -m unittest discover -s "$PKG/tests" -t "$PKG" 2>&1 | tee "$OUT/tests.txt"
grep -Eq '^\.{11}$' "$OUT/tests.txt"
grep -Eq '^Ran 11 tests ' "$OUT/tests.txt"
grep -Fx 'OK' "$OUT/tests.txt"

# The build report carries the runtime output path; that one field is not artwork identity.
"$PY" -B - "$OUT/build-report.json" "$KIT/build-report.json" <<'PY'
import json
import sys
with open(sys.argv[1], encoding='utf-8') as f:
    actual = json.load(f)
with open(sys.argv[2], encoding='utf-8') as f:
    expected = json.load(f)
for report in (actual, expected):
    report.pop('svg', None)  # shipped copies already have the runtime path stripped
assert actual == expected
assert actual['missing_objects'] == actual['undeclared_parts'] == []
PY

if [[ -n "$SVG_CMP" ]]; then
    cmp "$OUT/artwork.svg" "$SLICE/$SVG_CMP"
else
    printf '%s  %s\n' "$WANT_SVG" "$OUT/artwork.svg" | sha256sum --check --quiet
fi
cmp "$OUT/artwork.png" "$KIT/artwork.png"
printf '%s: SVG %s, PNG %s, report equal after dropping its runtime path, ' \
    "$1" "${WANT_SVG:0:8}" "${WANT_PNG:0:8}"
printf '11 tests passed with no skips.\n'
