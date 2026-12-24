#!/usr/bin/env bash
set -eu
for pair in seaglass:1137 pair:1142 noarc:1143 pairplain:1144 drawcloth:1147 broadturn:1148; do
    x=$1/${pair%:*}/check1
    y=$2/p${pair#*:}
    mkdir -p "$y"
    for f in draft-fullres side-by-side region-{1..3}; do
        cp "$x/$f.png" "$y/"
        cmp "$x/$f.png" "$y/$f.png"
    done
    scripts/draw compare image.jpg "$x/draft-fullres.png" --region 700,710,324,314 --zoom 2 -o "$y/06.png"
done
