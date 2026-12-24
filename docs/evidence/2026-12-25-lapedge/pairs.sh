#!/usr/bin/env bash
set -eu
for pair in seaglass:1137 waistwing:1152 earlylap:1158 winglap:1159; do
    x=$1/${pair%:*}/check1
    y=$2/p${pair#*:}
    mkdir -p "$y"
    for f in draft-fullres side-by-side region-{1..3}; do
        cp "$x/$f.png" "$y/"
        cmp "$x/$f.png" "$y/$f.png"
    done
    scripts/draw compare image.jpg "$x/draft-fullres.png" --region 405,525,350,340 --zoom 2 -o "$y/06.png"
done
