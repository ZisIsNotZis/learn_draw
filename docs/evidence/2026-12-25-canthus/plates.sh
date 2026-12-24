#!/usr/bin/env bash
# Neutral copies for report-only reads and two scales of paired comparisons.
set -eu
root=$(realpath "$1")
dir=$(realpath "$2")
case ${3:-canthus} in
  canthus) pairs=(shade:1029 reach:1033 bank:1034 both:1035) ;;
  azure) pairs=(shade:1029 reach:1033 azure:1039 azurewide:1040) ;;
  lids) pairs=(swing:1097 incline:1106 settle:1107 bothsoft:1108 arch:1112 tuckline:1113 quietarch:1114) ;;
  rim) pairs=(arch:1112 pointed:1118 bowed:1119 wrap:1120 limbus:1121 wrapink:1122 fore:1127) ;;
  *) exit 1 ;;
esac
mkdir -p "$dir"
for pair in "${pairs[@]}"; do
  v=${pair%:*}
  y=$dir/p${pair#*:}
  mkdir -p "$y"
  x=$root/$v/check1
  for name in draft-fullres side-by-side region-1 region-2 region-3; do
    cp "$x/$name.png" "$y/$name.png"
    cmp "$x/$name.png" "$y/$name.png"
  done
  scripts/draw compare image.jpg "$x/draft-fullres.png" --region 460,0,500,510 --zoom 1 -o "$root/${v}u.png"
  scripts/draw compare image.jpg "$x/draft-fullres.png" --region 590,210,220,122 --zoom 3 -o "$root/${v}e.png"
  cp "$root/${v}u.png" "$y/06.png"
  cp "$root/${v}e.png" "$y/07.png"
done
.venv/bin/python -B docs/evidence/2026-12-25-${3:-canthus}/verify.py "$root"
