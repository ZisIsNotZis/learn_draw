#!/usr/bin/env bash
set -eu
for pair in fore:1127 drift:1129 lagoon:1130 ebb:1131 underpool:1132 overpool:1133; do
    x=$1/${pair%:*}/check1
    y=$2/p${pair#*:}
    mkdir -p "$y"
    for f in draft-fullres side-by-side region-{1..3}; do
        cp "$x/$f.png" "$y/"
        cmp "$x/$f.png" "$y/$f.png"
    done
    scripts/draw compare image.jpg "$x/draft-fullres.png" --region 0,300,640,460 --zoom 1 -o "$y/06.png"
done
