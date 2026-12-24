#!/usr/bin/env bash
# Rebuild each study in an empty directory. All comparisons run outside it.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-saddle
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/saddle.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in fanseat lapdip kneeroll saddleroll lipweave deepweave; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    for test in support tilt overlap; do "$py" -B "$w/../2026-12-24-thigh/$test.py" > "$r/$v.$test"; done
    for test in roll cross selfcheck geometry; do "$py" -B "$w/$test.py" > "$r/$v.$test"; done
    "$py" -B "$w/../2026-12-24-grip/contact.py" >"$r/$v.contact"
    case "$v" in
      saddleroll|lipweave|deepweave)
        "$py" -B "$w/motion.py" > "$r/$v.motion"
        cmp "$r/saddleroll.motion" "$r/$v.motion" ;;
    esac
    if [[ $v == lipweave ]]; then "$py" -B "$w/exposure.py" > "$r/$v.exposure"; fi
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
  "$py" -B "$w/trim.py" "$png"
  "$py" -B "$w/profile.py" "$x/$p/artwork.svg"
  "$py" -B "$w/anatomy.py" "$x/$p/artwork.svg"
  sha256sum "$png" "$x/$p/artwork.svg"
  scripts/draw compare image.jpg "$png" --region 145,625,630,360 --zoom 1 -o "$x/saddle.png"
  case "$v" in saddleroll|lipweave|deepweave) scripts/draw compare image.jpg "$png" --region 355,712,255,177 --zoom 2 -o "$x/detail.png" ;; esac
done
"$py" -B "$w/verify.py" "$r"
