#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
o=docs/evidence/2026-12-25-rail
i=docs/evidence/2026-12-25-azure
w=docs/evidence/2026-12-25-hitch
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
study=$(mktemp -d "$root/probes.XXXXXX")
py=("$PWD/.venv/bin/python" -B)
for v in linear ease late chord equal grain spring ray bow rib panel gusset inner; do
  x=$study/$v
  mkdir -p "$x/$p"
  cp -r "$root/recede/$p/source" "$x/$p"
  cp -r "$root/recede/scripts" "$x/"
  patch -p1 -d "$x" <"$w/pin.patch"
  patch -p1 -d "$x" <"$o/$v.patch"
  export PYTHONPATH=$x/$p:$x
  case $v in
    panel|gusset)
      if "${py[@]}" "$i/cross.py" >"$x/cross" 2>&1; then exit 1; fi
      grep 'ValueError: polygon is self-intersecting' "$x/cross" ;;
    inner)
      "${py[@]}" "$w/winding.py"
      "${py[@]}" "$i/cross.py" ;;
    *) "${py[@]}" "$w/winding.py" --negative ;;
  esac
done
for v in insert crest; do
  x=$root/$v
  export PYTHONPATH=$x/$p:$x
  for test in "$o/mesh" "$w/winding" "$i/cross" docs/evidence/2026-12-24-loop/stations "$i/flank" docs/evidence/2026-12-25-elbow/pose docs/evidence/2026-12-25-pleat/proof; do
    "${py[@]}" "$test.py"
  done
  "${py[@]}" docs/evidence/2026-12-16-grasp/support.py --strict
done
