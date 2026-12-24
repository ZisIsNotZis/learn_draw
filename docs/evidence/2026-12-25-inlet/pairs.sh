#!/usr/bin/env bash
set -eu
for pair in fore:1127 inlet:1134 highbank:1135 highinlet:1136; do
    x=$1/${pair%:*}/check1
    y=$2/p${pair#*:}
    mkdir -p "$y"
    for f in draft-fullres side-by-side region-{1..3}; do
        cp "$x/$f.png" "$y/"
        cmp "$x/$f.png" "$y/$f.png"
    done
    scripts/draw compare image.jpg "$x/draft-fullres.png" --region 720,545,250,270 --zoom 2 -o "$y/06.png"
done
