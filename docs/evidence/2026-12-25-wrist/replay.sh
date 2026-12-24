#!/usr/bin/env bash
# Run in the repository root with an empty directory as the argument.
set -eu
r=$(realpath "$1")
w=docs/evidence/2026-12-25-wrist
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
unset PYTHONPATH
for v in winglap heel roundpad cupped; do
    x="$r/$v"
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
    (
        export PYTHONPATH="$x/$p:$x"
        "$py" -B "$w/turn.py"
        if [[ $v == roundpad ]]; then
            lower=docs/evidence/2026-12-25-cheekturn/lower.py
            "$py" -B "$lower" 780 820 850 875 900
            "$py" -B "$lower" --omit=A-underskirt 780 820
        fi
        "$py" -B "$w/pen.py"
        "$py" -B docs/evidence/2026-12-16-grasp/support.py --strict
        "$py" -B docs/evidence/2026-12-24-grip/contact.py
        case $v in winglap|heel) "$py" -B docs/evidence/2026-12-25-elbow/pose.py ;; esac
    )
    sha256sum "$x/check1/draft-fullres.png"
    for i in 1 2 3; do cmp "$r/winglap/check1/region-$i.png" "$x/check1/region-$i.png"; done
done
(
    cd "$r/roundpad"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$r/second.svg" --report "$r/second.json"
    cmp "$r/second.svg" "$p/artwork.svg"
)
"$py" "$w/window.py" "$r/winglap/check1/draft-fullres.png" "$r/plates"
export DRAW_REGION=700,710,324,314
set -- "$r" "$r/plates" winglap:1159 heel:1190 roundpad:1191 cupped:1192
bash "$h/pairs.sh" "$@"
"$py" "$h/verify.py" "$@"
"$py" docs/evidence/2026-12-24-axis/sample.py
"$py" "$w/lap.py" "$r/roundpad/check1/draft-fullres.png"
