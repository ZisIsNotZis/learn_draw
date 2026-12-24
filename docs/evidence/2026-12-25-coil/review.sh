#!/usr/bin/env bash
# Rebuild the cheek turns in isolation, checking geometry before rendering.
set -eu
d=docs/evidence/2026-12-16-return
c=docs/evidence/2026-12-25-coil
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=${1:-$(mktemp -d "$PWD/.tmp/coil.XXXXXX")}
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
unset PYTHONPATH
for v in browstack longcoil localcoil softcoil tuckcoil; do
  x=$r/${v}24
  if [[ $# == 0 ]]; then
    bash "$d/replay.sh" "$x" "$v" --prepare-only
  fi
  export PYTHONPATH=$x/$p:$x
  if [[ $v == localcoil ]]; then
    "$py" -B "$c/pose.py" --negative
    unset PYTHONPATH
    continue
  fi
  "$py" -B "$c/pose.py"
  "$py" -B "$c/support.py"
  "$py" -B "$c/ink.py"
  unset PYTHONPATH
  if [[ $# == 0 ]]; then
    (
      cd "$x"
      test ! -e image.jpg
      "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
      "$py" -B -m unittest discover -s "$p/tests" -t "$p"
    )
  fi
  if [[ $# == 0 || $v != browstack ]]; then
    for i in 1 2; do
      scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i" > "$x/check$i.log"
    done
  fi
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 580,160,320,300 --zoom 2 -o "$x/05.png"
done
"$py" -B "$c/verify.py" "$r"
"$py" -B "$c/window.py" image.jpg "$r"/{browstack,longcoil,softcoil,tuckcoil}24/check1/draft-fullres.png
