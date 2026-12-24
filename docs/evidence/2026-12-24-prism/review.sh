#!/usr/bin/env bash
# Rebuild each study in an empty directory. All comparisons run outside it.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-prism
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/prism.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in quillarc prismrise prismarc prismboth prismturn; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/../2026-12-24-returnlight/lights.py"
    if [[ $v == prismturn ]]; then "$py" -B "$w/../2026-12-24-grip/contact.py"; "$py" -B "$w/edge.py"; fi
    unset PYTHONPATH
    cd "$x"
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p"
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  png=$x/check1/draft-fullres.png
  sha256sum "$png" "$x/$p/artwork.svg"
  scripts/draw compare image.jpg "$png" --region 0,600,1024,424 --zoom 1 -o "$x/lap.png"
done
"$py" -B "$w/verify.py" "$r"
"$py" -B "$w/crossing.py" image.jpg
for v in prismboth prismturn; do
  "$py" -B "$w/crossing.py" "$r/${v}24/check1/draft-fullres.png"
done
