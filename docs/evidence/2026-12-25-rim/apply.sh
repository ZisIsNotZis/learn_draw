#!/usr/bin/env bash
# Layer the controlled studies on arch. Leaf and chord are unrendered counterexamples.
set -eu
d=docs/evidence/2026-12-25-rim
case $2 in
  pointed) set -- "$1" pointed ;;
  leaf) set -- "$1" pointed leaf ;;
  bowed) set -- "$1" pointed leaf bowed ;;
  chord) set -- "$1" pointed leaf chord ;;
  wrap) set -- "$1" pointed leaf chord wrap ;;
  limbus) set -- "$1" limbus ;;
  wrapink) set -- "$1" pointed leaf chord wrap limbus ;;
  fore) set -- "$1" pointed leaf chord wrap limbus fore ;;
  *) exit 1 ;;
esac
root=$1
shift
for layer in "$@"; do
  patch -p1 -d "$root" <"$d/$layer.patch"
done
