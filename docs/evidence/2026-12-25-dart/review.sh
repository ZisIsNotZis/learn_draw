#!/usr/bin/env bash
# Rebuild the paper study without the teacher, then check all native panes.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-25-dart
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/dart.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in glintseat bankfront dartfront; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$w/../2026-12-24-blousing/proof.py" --continuous
  "$py" -B "$w/channel.py"
  "$py" -B "$w/side.py"
  "$py" -B "$w/../2026-12-25-globe/blouse.py"
  unset PYTHONPATH
  (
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
  "$py" "$w/edge.py" image.jpg "$png"
  scripts/draw compare image.jpg "$png" --region 400,370,600,460 --zoom 1 -o "$x/bodice.png"
  scripts/draw compare image.jpg "$png" --region 566,545,220,190 --zoom 3 -o "$x/seam.png"
done
"$py" "$w/verify.py" "$r"
