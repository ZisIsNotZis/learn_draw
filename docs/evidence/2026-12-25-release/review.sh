#!/usr/bin/env bash
# Rebuild both folds without the teacher, then verify their native checks.
set -eu
d=docs/evidence/2026-12-16-return
c=docs/evidence/2026-12-25-release
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=${1:-$(mktemp -d "$PWD/.tmp/release.XXXXXX")}
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in shortloop early; do
  x=$r/${v}24
  if [[ $# == 0 ]]; then
    bash "$d/replay.sh" "$x" "$v" --prepare-only
    (
      cd "$x"
      unset PYTHONPATH
      "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
      "$py" -B -m unittest discover -s "$p/tests" -t "$p"
    )
  fi
  PYTHONPATH=$x/$p:$x "$py" -B "$c/probe.py"
  if [[ $# == 0 || $v == early ]]; then
    for i in 1 2; do
      scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i" > "$x/check$i.log"
    done
  fi
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,704,512,320 --zoom 2 -o "$x/03.png"
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
done
PYTHONPATH=$x/$p:$x "$py" -B "$c/isolate.py" "$r"/{shortloop,early}24/"$p/source/full/figure.py"
"$py" -B "$c/verify.py" "$r/shortloop24" "$r/early24"
"$py" -B "$c/../2026-12-25-ray/opening.py" "$x/$p/artwork.svg" image.jpg "$x/check1/draft-fullres.png"
"$py" -B "$c/shelf.py" "$x/$p/artwork.svg" image.jpg "$x/check1/draft-fullres.png"
