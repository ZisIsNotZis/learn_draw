#!/usr/bin/env bash
# Rebuild the paper study without the teacher, then check all native panes.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-25-pleat
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/pleat.XXXXXX")
echo "$r"
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in bankfront lappleat lapink openloop rollloop; do
  x=$r/${v}24
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  export PYTHONPATH=$x/$p:$x
  args=()
  if [[ $v == bankfront ]]; then args+=(--control); fi
  "$py" -B "$w/proof.py" "${args[@]}"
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
"$py" -B "$w/verify.py" "$r"
"$py" "$w/lining.py" image.jpg "$r"/{lappleat,openloop,rollloop}24/check1/draft-fullres.png
# Restore the old crossing only in a disposable geometry check.
x=$r/cross
bash "$d/replay.sh" "$x" lappleat --prepare-only
patch --batch --fuzz=0 -d "$x" -p1 < "$w/cross.patch"
PYTHONPATH=$x/$p:$x "$py" -B "$w/proof.py" --negative --quick
