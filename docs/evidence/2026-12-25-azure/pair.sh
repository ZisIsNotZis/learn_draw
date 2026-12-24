#!/usr/bin/env bash
# Control and flank at whole scale, with an enlarged view across the lap.
set -eu
root=$(realpath "$1")
shifted=${3:-azure}
case "$shifted" in
  azure) pairs=(azurewide:1040 recede:1044) ;;
  hitch) pairs=(recede:1044 saddle:1047 tuck:1048 flare:1049) ;;
  rail) pairs=(recede:1044 tuck:1048 insert:1052 crest:1053) ;;
  bias) pairs=(crest:1053 spill:1056 bias:1057 confluence:1058) ;;
  wedge) pairs=(crest:1053 bias:1057 wedge:1061) ;;
  border) pairs=(crest:1053 lipband:1064 trainband:1065 twobands:1066) ;;
  seat) pairs=(crest:1053 trainband:1065 seatband:1069 pairedge:1070) ;;
  unroll) pairs=(pairedge:1070 rewind:1076 fall:1077 stitch:1078) ;;
  *) exit 1 ;;
esac
for pair in "${pairs[@]}"; do
  x=$root/${pair%:*}/check1
  y=$2/p${pair#*:}
  mkdir -p "$y"
  for n in draft-fullres side-by-side region-1 region-2 region-3; do
    cp "$x/$n.png" "$y/$n.png"
    cmp "$x/$n.png" "$y/$n.png"
  done
  scripts/draw compare image.jpg "$x/draft-fullres.png" --region 470,580,520,420 --zoom 2 -o "$y/08.png"
done
.venv/bin/python -B docs/evidence/2026-12-25-azure/pair.py "$root" "$2" "${pairs[@]}"
