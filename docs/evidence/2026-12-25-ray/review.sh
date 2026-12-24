#!/usr/bin/env bash
# Rebuild both exposures without the teacher, then verify their native checks.
set -eu
d=docs/evidence/2026-12-16-return
c=docs/evidence/2026-12-25-ray
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=${1:-$(mktemp -d "$PWD/.tmp/ray.XXXXXX")}
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in shortloop rayturn; do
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
  if [[ $# == 0 || $v == rayturn ]]; then
    for i in 1 2; do
      scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i" > "$x/check$i.log"
    done
  fi
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,704,512,320 --zoom 2 -o "$x/03.png"
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
done
"$py" -B "$c/verify.py" "$r/shortloop24" "$r/rayturn24"
"$py" -B "$c/../2026-12-25-petal/owners.py" "$x/$p/artwork.svg" "$x/check1/draft-fullres.png"
"$py" -B "$c/opening.py" "$x/$p/artwork.svg" image.jpg "$x/check1/draft-fullres.png"
for file in image.jpg "$x/check1/draft-fullres.png"; do
  "$py" -B "$c/../2026-12-24-proportions/bands.py" "$file"
done
