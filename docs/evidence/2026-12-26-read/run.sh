#!/usr/bin/env bash
# Supply an isolated hipgrain build and a fresh output directory.
set -eu
x=$(realpath "$1")
r=$(realpath "$2")
d=$PWD/docs/evidence/2026-12-26-read
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
mkdir -p "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
probe(){
    local v=$1
    (cd "$x" && PYTHONPATH="$x/$p:$x" "$py" -B "$d/omit.py" "$v" "$r/$v.svg")
    for n in 1 2; do
        scripts/draw check "$r/$v.svg" --ref image.jpg --pane 1024 --outdir "$r/$v$n" >"$r/$v$n.log"
    done
    cmp "$r/$v"{1,2}/draft-fullres.png
}
ids=()
for v in nose lip both; do probe "$v" & ids+=($!); done
result=0
for id in "${ids[@]}"; do wait "$id" || result=1; done
if (( result )); then exit 1; fi
"$py" "$d/plates.py" "$x" "$r"
PYTHONPATH="$x/$p:$x" "$py" -B "$d/bank.py" "$x/check1/draft-fullres.png"
