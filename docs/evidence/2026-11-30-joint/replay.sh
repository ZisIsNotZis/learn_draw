#!/usr/bin/env bash
# Rebuild the frozen joint revision from its YAML and check the scope of the change.
# Portable: finds the enclosing checkout from this file's location; never uses CWD.
set -euo pipefail

case $#:$* in
    0:) png=0 ;;
    1:--png) png=1 ;;
    *) echo 'usage: replay.sh [--png]' >&2; exit 2 ;;
esac

pkg=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
repo=$(cd -- "$pkg/../../.." && pwd -P)
draw="$repo/scripts/draw"

# Tooling dependency, stated rather than discovered as a traceback.
# These YAMLs use the `assemble` schema (camera + named boxes); its compiler is
# scripts/assemble.py. When this pack was frozen that module was present in the
# author's tree but NOT tracked by Git, so a bare clone cannot rebuild yet.
if [[ ! -f $repo/scripts/assemble.py ]]; then
    cat >&2 <<'MSG'
replay: scripts/assemble.py is missing from this checkout.

  These YAMLs use the `assemble` schema (camera + named boxes), and the compiler for
  that schema lives in scripts/assemble.py. At the time this pack was frozen, that
  module existed in the author's working tree but was not tracked by Git, so a fresh
  clone cannot rebuild the SVGs yet.

  Re-run inside a checkout that has scripts/assemble.py, or once that module and the
  `assemble` subcommand are committed. Do not reconstruct the SVGs by hand; the frozen
  hashes in RESULT.md are the reference.

MSG
    exit 1
fi

if [[ ! -x $draw ]]; then
    echo 'replay: scripts/draw is missing or not executable' >&2
    exit 1
fi

# The frozen SVGs came out of one specific tool chain. Print the fingerprints of
# what is actually here, so a mismatch in the builder is visible instead of being
# misread as a geometry difference.
for f in scripts/assemble.py scripts/draw.py scripts/draw; do
    if [[ -f $repo/$f ]]; then
        printf 'tool %-20s %s
' "$f" "$(sha256sum -- "$repo/$f" | cut -c1-8)"
    fi
done

mkdir -p -- "$repo/.tmp"
work=$(mktemp -d "$repo/.tmp/joint.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
export TMPDIR="$work"
# Hosts with a thread quota fail inside OpenBLAS before any geometry is checked.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

compare() {
    if ! cmp -s -- "$1" "$2"; then
        printf 'replay: %s differs from the frozen artifact (or is missing)\n' "${1##*/}" >&2
        exit 1
    fi
}

for version in before after; do
    "$draw" assemble "$pkg/$version.yaml" -o "$work/$version.svg"
    compare "$pkg/$version.svg" "$work/$version.svg"
    printf '%s: SVG byte match\n' "$version"
done

# Scope check. The revision is NOT only a new pin: it touches five boxes inside
# `cargo`/`hoist`. Those are the only ones allowed to differ; a sixth is scope creep.
cat > "$work/scope.py" <<'PY'
import re, sys

def boxes(path):
    out = {}
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\s*([a-z_]+):\s*(\{.*\})\s*$', line)
        if m:
            out[m.group(1)] = m.group(2)
    return out

before, after = boxes(sys.argv[1]), boxes(sys.argv[2])
enumerated = before.keys() | after.keys()
may = {'eye_pin', 'eye_crown', 'eye_left', 'eye_right', 'clevis'}
touched = {k for k in enumerated if before.get(k) != after.get(k)}
extra = touched - may
if extra:
    sys.exit('replay: boxes changed outside the joint: ' + ', '.join(sorted(extra)))
if not touched:
    sys.exit('replay: the two YAMLs are identical; expected a joint change')
print(' '.join(sorted(touched)))
PY

py="$repo/.venv/bin/python"
[[ -x $py ]] || py=python3
scope=$("$py" "$work/scope.py" "$pkg/before.yaml" "$pkg/after.yaml")
printf 'joint scope changed these boxes only: %s\n' "$scope"

if (( png )); then
    # PNG identity is only expected on the recorded machine/Chrome. Report it, never require it.
    if ! "$draw" check "$work/after.svg" --outdir "$work/after-check" > "$work/check.log" 2>&1; then
        echo 'png: render did not complete here; the SVG replay above is the portable evidence' >&2
        cat "$work/check.log" >&2
        exit 1
    fi
    if cmp -s -- "$pkg/after.png" "$work/after-check/draft-fullres.png"; then
        echo 'after: full-size PNG byte match on this machine'
    else
        echo 'after: PNG bytes differ from the frozen file (expected off the recorded machine);'
        echo '       compare pixels if you need an image-level check, not bytes.'
    fi
fi
