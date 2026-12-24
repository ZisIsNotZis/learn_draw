#!/usr/bin/env bash
# Run in the worktree root with a fresh destination.
set -eu
r=$(realpath "$1")
h=docs/evidence/2026-12-25-headframe
d=docs/evidence/2026-12-25-cheekturn
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in winglap bevel drape nestcurl; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
    (
        export PYTHONPATH="$r/$v/$p:$r/$v"
        "$py" -B "$h/support.py"
        "$py" -B "$h/edge.py"
        "$py" -B docs/evidence/2026-12-25-coil/pose.py
        if [[ $v == winglap ]]; then "$py" -B "$d/lower.py"; fi
        case $v in winglap|bevel) "$py" -B "$d/joint.py" ;; esac
    )
    sha256sum "$r/$v/check1/draft-fullres.png"
    for i in 1 2 3; do
        cmp "$r/winglap/check1/region-$i.png" "$r/$v/check1/region-$i.png"
    done
done
set -- "$r" "$r/plates" winglap:1159 bevel:1177 drape:1178 nestcurl:1179
bash "$h/pairs.sh" "$@"
"$py" -B "$h/verify.py" "$@"
"$py" -B docs/evidence/2026-12-24-axis/sample.py
