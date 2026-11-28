#!/bin/sh
set -eu

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
root=$(CDPATH= cd -- "$here/../.." && pwd)
PY=${PY:-"$root/.venv/bin/python"}
work=$(mktemp -d)
printf 'Rebuild directory: %s\n' "$work"
"$PY" -B "$here/scene.py" "$work/rebuilt"
for file in art.svg art.png; do
    cmp "$here/$file" "$work/rebuilt/$file"
    printf 'Byte match: %s\n' "$file"
done
