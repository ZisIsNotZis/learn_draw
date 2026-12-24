#!/usr/bin/env bash
# Rebuild the paper study without the teacher, then check all native panes.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-25-pleat
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/petal.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in lappleat openloop shortloop petalloop; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$w/proof.py"
  "$py" -B "$w/../2026-12-25-petal/section.py"
  "$py" -B "$w/turn.py"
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
  scripts/draw compare image.jpg "$png" --region 200,748,440,276 --zoom 2 -o "$x/02.png"
done
"$py" -B "$w/verify.py" "$r" lappleat openloop shortloop petalloop
"$py" "$w/lining.py" image.jpg "$r"/{lappleat,openloop,shortloop,petalloop}24/check1/draft-fullres.png
export PYTHONPATH=$x/$p:$x
"$py" -B "$w/../2026-12-25-petal/isolate.py" "$r"/{openloop,shortloop,petalloop}24/"$p/source/full/figure.py"
"$py" -B "$w/../2026-12-25-petal/crop.py" "$r"/{shortloop,petalloop}24/"$p/artwork.svg"
"$py" "$w/../2026-12-25-petal/bands.py" image.jpg "$r/shortloop24/check1/draft-fullres.png"
"$py" -B "$w/../2026-12-25-petal/owners.py" "$r/shortloop24/$p/artwork.svg" "$r/shortloop24/check1/draft-fullres.png"
export PYTHONPATH=$r/shortloop24/$p:$r/shortloop24
"$py" -B "$w/../2026-12-25-petal/phase.py"
