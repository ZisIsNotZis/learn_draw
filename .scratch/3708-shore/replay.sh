#!/bin/sh
# Run from the checkout root. All outputs go to a new directory outside it.
set -eu
PY=${PY:-.venv/bin/python}
slice=.scratch/3708-shore
"$PY" -B -c 'import numpy; from ctypes import CDLL; from ctypes.util import find_library; [CDLL(find_library(n) or n) for n in ("rsvg-2", "cairo", "gobject-2.0")]'
work=$(mktemp -d /tmp/learn-draw-shore.XXXXXX)
printf 'Work: %s\n' "$work"
rev() { "$PY" -B "$slice/revise.py" --doc "$work/document" "$@"; }

rev build
before=$(rev history)
printf '%s\n' "$before"
printf '%s\n' "$before" | grep -q '^\* v002  '
rev open v001                       # viewing does not switch
[ "$(rev history)" = "$before" ]
rev restore v001
current=$(rev open)
printf '%s\n' "$current"
printf '%s\n' "$current" | grep -q '^v001  '
rev open v002                       # still readable; keeps v001 current
[ "$(rev open)" = "$current" ]
rev history

for ext in png svg; do
    cmp "$slice/plate-a.$ext" "$work/document/versions/v001/art.$ext"
    cmp "$slice/plate-b.$ext" "$work/document/versions/v002/art.$ext"
done
printf '%s\n' 'PASS: restored v001 and retained v002; all four rebuilt files match.'
