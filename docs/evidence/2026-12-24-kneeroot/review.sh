#!/usr/bin/env bash
# Rebuild each study in an empty directory. All comparisons run outside it.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-kneeroot
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/train.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in bridgefold kneefan hipfan twinfan fanfacing fantip fanboth trainarch trainroll trainarc turnseat; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/threads.py" >"$r/$v.threads"
    case "$v" in
      twinfan|fanfacing|fanboth|trainarch|trainroll|trainarc|turnseat) "$py" -B "$w/joint.py" >"$r/$v.joint" ;;
    esac
    case "$v" in
      trainroll|trainarc|turnseat) "$py" -B "$w/turn.py" >"$r/$v.turn" ;;
    esac
    "$py" -B "$w/../2026-12-16-grasp/support.py" --strict
    "$py" -B "$w/../2026-12-24-grip/contact.py"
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
  "$py" -B "$w/tip.py" image.jpg "$png"
  "$py" -B "$w/../2026-12-24-gesture/frames.py" "$png" "$x"
  scripts/draw compare image.jpg "$png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
  scripts/draw compare image.jpg "$png" --region 0,730,740,294 --zoom 1 -o "$x/fan.png"
done
"$py" -B "$w/compare.py" "$r"
