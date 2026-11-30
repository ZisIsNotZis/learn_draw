#!/usr/bin/env bash
# Rebuild both frozen studies via the same entry a new author uses.
set -euo pipefail

case $#:$* in
    0:) png=0 ;;
    1:--png) png=1 ;;
    *) echo 'usage: replay.sh [--png]' >&2; exit 2 ;;
esac

pkg=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
repo=$(cd -- "$pkg/../../.." && pwd -P)
draw="$repo/scripts/draw"
if [[ ! -x $draw ]]; then
    echo 'replay: run from a copy of the study inside the learn_draw checkout' >&2
    exit 1
fi
mkdir -p -- "$repo/.tmp"
work=$(mktemp -d "$repo/.tmp/transfer.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
export TMPDIR="$work"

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
    if (( png )); then
        if ! "$draw" check "$work/$version.svg" --outdir "$work/$version-check" > "$work/check.log" 2>&1; then
            cat "$work/check.log" >&2
            exit 1
        fi
        compare "$pkg/$version.png" "$work/$version-check/draft-fullres.png"
        printf '%s: full-size PNG byte match\n' "$version"
    fi
done
