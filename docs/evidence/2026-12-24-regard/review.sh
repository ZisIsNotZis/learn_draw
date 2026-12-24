#!/usr/bin/env bash
# Keep all comparisons and the removable paper strip outside the drawing.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-regard
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/regard.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in saddleroll jawturn orbitlift sightline downlook browseat lowregard lowpupil templerise templegaze; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  export PYTHONPATH=$x/$p:$x
  case "$v" in
    orbitlift|sightline|downlook|browseat|lowregard)
      "$py" -B "$w/../2026-12-24-brow/axis.py" --reject --shared >"$r/$v.eyes"
      "$py" -B "$w/../2026-12-24-orbit/support.py" >"$r/$v.lids"
      case "$v" in sightline|downlook) grep -F '35 -2 {' "$r/$v.eyes" | grep A-pupil-left ;; esac
      case "$v" in sightline) ;; *) grep -F '29 -2 {' "$r/$v.lids" | grep A-lash-left ;; esac
      unset PYTHONPATH
      continue ;;
  esac
  case "$v" in
    jawturn|templegaze)
      "$py" -B "$w/turn.py" "$r/saddleroll24/$p/source/full/figure.py"
      for test in rest/seat hairbanks/rows lockdepth/contact lockdepth/route; do
        "$py" -B "$w/../2026-12-24-$test.py"
      done
      "$py" -B "$w/../2026-12-24-sleevewind/clearance.py" --guide ;;
  esac
  "$py" -B "$w/../2026-12-24-brow/axis.py" --shared
  "$py" -B "$w/../2026-12-24-orbit/support.py" --strict
  "$py" -B "$w/../2026-12-24-lash/locks.py"
  if [[ $v == templegaze ]]; then
    "$py" -B "$w/factors.py" "$r"/{jawturn,lowpupil,templerise,templegaze}24/"$p/source/full/figure.py"
  fi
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
  scripts/draw compare image.jpg "$png" --region 460,0,500,510 --zoom 1 -o "$x/u.png"
  scripts/draw compare image.jpg "$png" --region 590,210,220,122 --zoom 3 -o "$x/e.png"
  case "$v" in saddleroll|jawturn) "$py" "$w/card.py" "$x/u.png" "$x/c.png" ;; esac
  for source in image.jpg "$png"; do
    "$py" "$w/landmarks.py" "$source"
    "$py" "$w/colour.py" "$source"
    "$py" "$w/../2026-12-24-rest/features.py" "$source"
  done
done
"$py" "$w/verify.py" "$r"
