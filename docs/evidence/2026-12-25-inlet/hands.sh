#!/usr/bin/env bash
set -eu
for pair in inlet:1134 seaglass:1137 blush:1138; do
    x=$1/${pair%:*}/check1
    y=$2/p${pair#*:}
    mkdir -p "$y"
    for f in draft-fullres side-by-side region-{1..3}; do
        cp "$x/$f.png" "$y/"
        cmp "$x/$f.png" "$y/$f.png"
    done
    scripts/draw compare image.jpg "$x/draft-fullres.png" --region 730,610,236,390 --zoom 2 -o "$y/07.png"
done
