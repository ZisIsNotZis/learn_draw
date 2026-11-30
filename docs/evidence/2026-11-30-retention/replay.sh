#!/usr/bin/env bash
# Rebuild the delivered study from its YAML and check it byte for byte.
# Portable: locates the enclosing checkout from this file, never from CWD.
set -euo pipefail

case $#:$* in
    0:) ;;
    *) echo 'usage: replay.sh' >&2; exit 2 ;;
esac

pkg=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)

# Find the enclosing checkout by walking up for scripts/draw, so the pack works both
# from .scratch/<name>/ while authoring and from docs/evidence/<pack>/ once published.
repo=
here=$pkg
while [[ $here != / ]]; do
    if [[ -f $here/scripts/draw ]]; then repo=$here; break; fi
    here=$(dirname -- "$here")
done
if [[ -z $repo ]]; then
    echo 'replay: cannot find the enclosing checkout (no scripts/draw above this file)' >&2
    exit 1
fi

if [[ ! -f $repo/scripts/assemble.py ]]; then
    cat >&2 <<'MSG'
replay: scripts/assemble.py is missing from this checkout.

  These YAMLs use the `assemble` schema (camera + named boxes). Its compiler is
  scripts/assemble.py, tracked by Git since 26b8d784. A checkout at or after that
  commit can rebuild; an older one cannot. Re-run on 26b8d784 or later.

MSG
    exit 1
fi

# Interpreter. scripts/draw prefers <repo>/.venv/bin/python and otherwise falls back
# to the system python3, which usually has no numpy -- in a checkout with only tracked
# files that turns a missing prerequisite into a traceback. Resolve and check it here
# instead, and say what is wrong. Override with PYTHON=/path/to/python.
if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
elif [[ -x $repo/.venv/bin/python ]]; then
    python=$repo/.venv/bin/python
else
    python=$(command -v python3 || true)
fi
if [[ -z $python || ! -x $python ]] || ! "$python" -c 'import numpy' 2>/dev/null; then
    cat >&2 <<MSG
replay: need a Python with numpy; '${python:-none}' has none.

  draw.py requires numpy. Point PYTHON at an interpreter that has it, e.g.
      PYTHON=/path/to/venv/bin/python bash ${BASH_SOURCE[0]}
  This is a missing prerequisite, not a defect in the drawing.

MSG
    exit 1
fi

printf 'python %s\n' "$python"
for f in scripts/assemble.py scripts/draw.py; do
    [[ -f $repo/$f ]] && printf 'tool %-20s %s\n' "$f" "$(sha256sum -- "$repo/$f" | cut -c1-8)"
done

work=$(mktemp -d "${TMPDIR:-/tmp}/retention.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

"$python" "$repo/scripts/draw.py" assemble "$pkg/art/retained3.yaml" -o "$work/out.svg" > /dev/null
if ! cmp -s -- "$pkg/art/retained3.svg" "$work/out.svg"; then
    echo 'replay: rebuilt SVG differs from the delivered artifact' >&2
    exit 1
fi
echo 'retained3: SVG byte match'

# The retention is a property of the boxes, so check it from the source too: the
# drawing only has to make it visible, and this says whether there is anything to see.
"$python" "$pkg/check/geometry3.py" > "$work/geometry.txt" 2>&1 || {
    cat "$work/geometry.txt" >&2
    echo 'replay: the retention geometry check failed' >&2
    exit 1
}
printf 'retention geometry: %s assertions hold
' "$(grep -c '^PASS' "$work/geometry.txt")"

# Whether the drawing makes that retention READABLE is a separate question, and on the
# delivered image the answer is no. Report it as the slice's finding, not as a build
# failure: the artifact is correct and reproducible; the reading is what was measured.
if "$python" "$pkg/check/precheck.py" "$pkg/art/retained3.yaml" "$pkg/art/retained3.png" \
        > "$work/precheck.txt" 2>&1; then
    echo 'readability precheck: passed'
else
    echo 'readability precheck: FAILED -- this is the slice result, not a build error'
    grep '^FAIL' "$work/precheck.txt" | sed 's/^/  /'
fi

printf '
Delivered: art/retained3.yaml, art/retained3.svg, art/retained3.png (1:1).\n'
printf 'Look at art/retained3.png at its native 520x560 -- the size the blind readers judged.\n'
printf 'PNG bytes are same-machine only; the SVG is the reproducible artifact.\n'
