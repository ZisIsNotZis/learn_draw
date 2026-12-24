#!/usr/bin/env bash
# Compare the rejected supports with the receding thigh in isolated source trees.
set -eu
i=docs/evidence/2026-12-25-azure
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
root=$(realpath "$1")
study=$(mktemp -d "$root/probes.XXXXXX")
echo "$study"
for v in azurewide hip flank rest recede bear; do
  x=$study/$v
  mkdir -p "$x/$p"
  cp -r "$root/azurewide/$p/source" "$x/$p"
  cp -r "$root/azurewide/scripts" "$x/"
  if [[ $v != azurewide ]]; then patch -d "$x" -p1 <"$i/$v.patch"; fi
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$i/flank.py" >"$x/flank.log"
  if "$py" -B docs/evidence/2026-12-25-elbow/pose.py >"$x/pose.log" 2>&1; then
    case $v in hip|flank|rest) exit 1 ;; esac
  else
    case $v in
      hip) pattern="(31, -8, 8, {'A-skirt-front': 1})" ;;
      flank) pattern="(31, -8, 0, {'A-skirt-front': 1})" ;;
      rest) pattern="(31, -8, 8, {'A-underskirt': 1})" ;;
      *) cat "$x/pose.log"; exit 1 ;;
    esac
    grep -F "AssertionError: $pattern" "$x/pose.log"
  fi
  if [[ $v == recede || $v == azurewide ]]; then
    "$py" -B "$i/cross.py" >"$x/cross.log"
  fi
  if [[ $v == recede ]]; then
    cmp "$x/$p/source/full/figure.py" "$root/recede/$p/source/full/figure.py"
    "$py" -B docs/evidence/2026-12-24-loop/stations.py >"$x/stations.log"
    "$py" -B docs/evidence/2026-12-16-grasp/support.py --strict >"$x/support.log"
  fi
done
