#!/usr/bin/env bash
# Rebuild each study in an empty directory. All comparisons run outside it.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-hairbanks
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/hairbanks.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in tailwind windeye leeveil leeeye; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/rows.py" >"$r/$v.rows"
    "$py" -B "$w/../2026-12-24-proportions/audit.py"
    "$py" -B "$w/../2026-12-24-lockdepth/contact.py"
    "$py" -B "$w/../2026-12-24-lockdepth/route.py"
    "$py" -B "$w/../2026-12-24-sleevewind/clearance.py" --guide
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
  scripts/draw compare image.jpg "$png" --region 770,270,254,490 --zoom 2 -o "$x/banks.png"
done
"$py" -B "$w/plates.py" "$r"
