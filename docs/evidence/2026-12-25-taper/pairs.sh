#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "$1")
case ${3:-taper} in
  taper) pairs=(stitch:1078 fine:1081 back:1082 droop:1083 sliver:1084 hidden:1085) ;;
  fork) pairs=(droop:1083 hidden:1085 fork:1089 flaretip:1090 whisper:1091) ;;
  *) exit 1 ;;
esac
for v in "${pairs[@]}"; do
  x=$root/${v%:*}/check1
  y=$2/p${v#*:}
  mkdir -p "$y"
  for n in draft-fullres side-by-side region-1 region-2 region-3; do
    cp "$x/$n.png" "$y/$n.png"
    cmp "$x/$n.png" "$y/$n.png"
  done
  scripts/draw compare image.jpg "$x/draft-fullres.png" --region 770,270,254,490 --zoom 2 -o "$y/06.png"
done
.venv/bin/python -B docs/evidence/2026-12-25-taper/sections.py "$root" "$2" "${pairs[@]}"
