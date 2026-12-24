#!/usr/bin/env bash
# Rebuild each study in an empty directory. All comparisons run outside it.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-axis
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/axis.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in tipplane farpuff pinroll puffroll outerpuff outerroll; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/frame.py" "$v" >"$x/frame.txt"
    unset PYTHONPATH
    cd "$x"
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p"
  )
  cmp "$r/tipplane24/frame.txt" "$x/frame.txt"
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  png=$x/check1/draft-fullres.png
  "$py" -B "$w/stripe.py" "$png"
  sha256sum "$png" "$x/$p/artwork.svg"
  "$py" -B "$w/../2026-12-24-proportions/bands.py" "$png"
  scripts/draw compare image.jpg "$png" --region 520,350,460,410 --zoom 1 -o "$x/axis.png"
done
"$py" -B "$w/verify.py" "$r"
