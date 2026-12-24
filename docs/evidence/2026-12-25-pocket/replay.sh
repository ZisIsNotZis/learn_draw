#!/usr/bin/env bash
# Start at the worktree root with a fresh destination.
set -eu
r=$(realpath "$1")
d=docs/evidence/2026-12-25-pocket
h=docs/evidence/2026-12-25-headframe
l=docs/evidence/2026-12-25-laprise
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
unset PYTHONPATH
for pair in roundpad:0 sharedfold:0 shortleaf:6 drawleaf:5 boundleaf:3 hipgrain:3; do
    v=${pair%:*}
    x="$r/$v"
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
    sha256sum "$x/check1/draft-fullres.png"
    if [[ $v == roundpad ]]; then continue; fi
    (
        export PYTHONPATH="$x/$p:$x"
        "$py" -B "$d/self.py" "${pair#*:}"
        "$py" -B "$d/self.py" 0 --dense
        "$py" -B "$d/cross.py"
        "$py" -B "$l/seam.py"
        "$py" -B docs/evidence/2026-12-25-cheekturn/lower.py 790 800 810 820 830
        "$py" -B docs/evidence/2026-12-25-elbow/pose.py
        "$py" -B docs/evidence/2026-12-24-grip/contact.py >"$x/contact"
        cmp "$r/sharedfold/contact" "$x/contact"
    )
done
(
    cd "$r/hipgrain"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$r/rebuilt.svg" --report "$r/rebuilt.json"
    cmp "$r/rebuilt.svg" "$p/artwork.svg"
    diff <(tail -n+3 "$r/rebuilt.json") <(tail -n+3 "$p/build-report.json")
)
export DRAW_REGION=600,660,350,320
set -- "$r" "$r/plates" sharedfold:1207 shortleaf:1208 drawleaf:1209
bash "$h/pairs.sh" "$@" boundleaf:1210 hipgrain:1211
"$py" "$h/verify.py" "$@" boundleaf:1210
"$py" "$h/verify.py" "$@" hipgrain:1211
"$py" "$d/native.py" "$r" "$r/native"
"$py" "$d/check.py" "$r"
"$py" "$l/bands.py" "$r"/{sharedfold,shortleaf,drawleaf,boundleaf,hipgrain}/check1/draft-fullres.png
"$py" docs/evidence/2026-12-24-axis/sample.py
"$py" "$d/palm.py" "$r/hipgrain/check1/draft-fullres.png"
