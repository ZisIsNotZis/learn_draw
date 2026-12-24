#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
o=docs/evidence/2026-12-25-bias
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=("$PWD/.venv/bin/python" -B)
proof=docs/evidence/2026-12-24-blousing/proof.py
for v in spill bias confluence wedge; do
  export PYTHONPATH=$root/$v/$p:$root/$v
  case $v in
    spill|confluence) "${py[@]}" "$proof" --continuous ;;
  esac
  if [[ $v != spill ]]; then
    "${py[@]}" "$o/cloth.py"
    "${py[@]}" docs/evidence/2026-12-25-rail/mesh.py
  fi
done
# Negative control. More drop near the outer corner reverses a face.
x=$(mktemp -d "$root/drag.XXXXXX")
mkdir -p "$x/$p"
cp -r "$root/crest/$p/source" "$x/$p"
cp -r "$root/crest/scripts" "$x/"
patch -p1 -d "$x" <"$o/drag.patch"
export PYTHONPATH=$x/$p:$x
if "${py[@]}" "$proof" >"$x/output" 2>&1; then exit 1; fi
grep -F 'assert face_normal_z(*tri)>0' "$x/output"
