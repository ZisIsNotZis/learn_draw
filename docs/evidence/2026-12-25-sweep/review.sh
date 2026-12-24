#!/usr/bin/env bash
# Isolated full-figure builds, native comparisons, and repeated exposures.
set -eu
d=docs/evidence/2026-12-16-return
c=docs/evidence/2026-12-25-sweep
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=${1:-$(mktemp -d "$PWD/.tmp/sweep.XXXXXX")}
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
unset PYTHONPATH
for v in shortloop highpart vaultsweep streamed orbitsweep browstack; do
  x=$r/${v}24
  if [[ $# == 0 ]]; then
    bash "$d/replay.sh" "$x" "$v" --prepare-only
    (
      cd "$x"
      test ! -e image.jpg
      "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
      "$py" -B -m unittest discover -s "$p/tests" -t "$p"
    )
  fi
  if [[ $# == 0 || $v == vaultsweep || $v == streamed || $v == orbitsweep || $v == browstack ]]; then
    for i in 1 2; do
      scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i" > "$x/check$i.log"
    done
  fi
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 520,96,384,320 --zoom 2 -o "$x/04.png"
done
for v in vaultsweep streamed orbitsweep browstack; do
  x=$r/${v}24
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$c/probe.py" "$r/shortloop24/$p/source/full/figure.py"
  "$py" -B "$c/ends.py"
  "$py" -B "$c/pen.py"
  "$py" -B "$c/../2026-12-25-globe/exposure.py" --strict
done
"$py" -B "$c/verify.py" "$r"
"$py" -B "$c/curl.py"
