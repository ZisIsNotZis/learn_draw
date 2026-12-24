#!/usr/bin/env bash
# Probe the rejected cuts without rendering them, then check valid turns.
set -eu
root=$(realpath "$1")
study=$(mktemp -d "$root/probes.XXXXXX")
echo "$study"
o=docs/evidence/2026-12-25-hitch
i=docs/evidence/2026-12-25-azure
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
PYTHONPATH="$root/recede/$p:$root/recede" "$py" -B "$o/compare.py" "$study/control.json"
for v in lift feed pin arch saddle tuck flare; do
  x=$study/$v
  mkdir -p "$x/$p"
  cp -r "$root/recede/$p/source" "$x/$p"
  cp -r "$root/recede/scripts" "$x/"
  patch -p1 -d "$x" <"$o/$v.patch"
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$i/lining.py" image.jpg >"$x/lining"
  if [[ $v == lift || $v == feed ]]; then
    if "$py" -B "$i/cross.py" >"$x/cross" 2>&1; then exit 1; fi
    grep -F "('A-underskirt', 'A-underskirt'): 3" "$x/cross"
    if "$py" -B docs/evidence/2026-12-25-elbow/pose.py >"$x/pose" 2>&1; then exit 1; fi
    grep -F "AssertionError: (26, 0, 0, {'A-underskirt':" "$x/pose"
    continue
  fi
  "$py" -B "$o/bound.py" >"$x/bound"
  if [[ $v == pin || $v == arch ]]; then
    "$py" -B "$o/winding.py" --negative >"$x/winding"
    "$py" -B "$i/cross.py" >"$x/cross"
    "$py" -B docs/evidence/2026-12-25-elbow/pose.py >"$x/pose"
    continue
  fi
  "$py" -B "$o/winding.py" >"$x/winding"
  "$py" -B "$o/compare.py" "$study/control.json" "$v"
  cmp "$root/$v/$p/source/full/figure.py" "$x/$p/source/full/figure.py"
  "$py" -B "$i/cross.py" >"$x/cross"
  "$py" -B docs/evidence/2026-12-25-elbow/pose.py >"$x/pose"
  "$py" -B docs/evidence/2026-12-24-loop/stations.py >"$x/stations"
  "$py" -B "$i/flank.py" >"$x/flank"
  "$py" -B docs/evidence/2026-12-16-grasp/support.py --strict >"$x/hand"
  "$py" -B docs/evidence/2026-12-25-pleat/proof.py >"$x/pleat"
done
