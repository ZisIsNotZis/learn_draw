#!/usr/bin/env bash
# Build outside the reference tree and compare only completed SVGs.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-25-globe
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/globe.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in templerise glideiris vaultiris socketstill socketglide socketvault glintseat; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  export PYTHONPATH=$x/$p:$x
  "$py" -B "$w/../2026-12-24-lash/contact.py" >"$r/$v.contact"
  if [[ $v != templerise ]]; then
    flags=()
    case "$v" in glideiris|vaultiris) ;; *) flags+=(--strict) ;; esac
    "$py" -B "$w/exposure.py" "${flags[@]}" >"$r/$v.exp"
    case "$v" in
      glideiris|vaultiris)
        awk '$5>0{leak++} END{if(NR!=18 || leak!=9) exit 1}' "$r/$v.exp"
        unset PYTHONPATH
        continue ;;
      *) awk '$5!=0{exit 1} END{if(NR!=18) exit 1}' "$r/$v.exp" ;;
    esac
  fi
  "$py" -B "$w/reflection.py" >"$r/$v.reflect"
  if [[ $v == glintseat ]]; then
    "$py" -B "$w/blouse.py"
    "$py" -B "$w/chain.py" "$r"/{templerise,socketstill,socketglide,socketvault,glintseat}24/"$p/source/full/figure.py"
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
  "$py" "$w/../2026-12-24-regard/colour.py" image.jpg "$png"
  "$py" "$w/white.py" image.jpg "$png"
done
"$py" "$w/verify.py" "$r"
"$py" "$w/areas.py" "$r"/{templerise,socketstill,socketglide,socketvault,glintseat}24/"$p/artwork.svg"
