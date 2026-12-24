#!/usr/bin/env bash
set -eu
if (( $# == 2 )); then
    set -- "$@" winglap:1159 azimuth:1174 incline:1175 oblique:1176
fi
for pair in "${@:3}"; do
    x=$1/${pair%:*}/check1
    y=$2/p${pair#*:}
    mkdir -p "$y"
    for f in draft-fullres side-by-side region-{1..3}; do
        cp "$x/$f.png" "$y/"
        cmp "$x/$f.png" "$y/$f.png"
    done
    scripts/draw compare image.jpg "$x/draft-fullres.png" --region "${DRAW_REGION:-550,130,310,300}" --zoom 2 -o "$y/06.png"
done
