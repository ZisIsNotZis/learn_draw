#!/usr/bin/env bash
set -eu
d=docs/evidence/2026-12-25-current
e=docs/evidence/2026-12-25-inlet
case $2 in
  inlet) set -- "$1" "$d/overpool" "$d/ebb" ;;
  seaglass|blush) set -- "$1" "$d/overpool" "$d/ebb" "$e/$2" ;;
  highbank) set -- "$1" "$e/highbank" ;;
  highinlet) set -- "$1" "$e/highbank" "$d/overpool" "$d/ebb" ;;
  *) exit 1 ;;
esac
root=$1
shift
for change; do patch -p1 -d "$root" <"$change.patch"; done
