#!/usr/bin/env bash
# Run from the worktree root with a fresh destination.
set -eu
r=$(realpath "$1")
d=docs/evidence/2026-12-25-laprise
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in roundpad kneeweave hipweave wrapweave; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
    (
        export PYTHONPATH="$r/$v/$p:$r/$v"
        if [[ $v == roundpad ]]; then
            "$py" -B "$d/thread.py"
            "$py" -B "$d/branch.py"
        else
            "$py" -B docs/evidence/2026-12-25-border/support.py --facing
        fi
        "$py" -B "$d/seam.py"
    )
    sha256sum "$r/$v/check1/draft-fullres.png"
done
export DRAW_REGION=250,690,620,300
set -- "$r" "$r/plates" roundpad:1191 kneeweave:1199 hipweave:1200 wrapweave:1201
bash "$h/pairs.sh" "$@"
"$py" "$h/verify.py" "$@"
"$py" "$d/bands.py" "$r"/{roundpad,kneeweave,hipweave,wrapweave}/check1/draft-fullres.png
"$py" "$d/compare.py" "$r"
