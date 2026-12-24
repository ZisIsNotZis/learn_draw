#!/usr/bin/env bash
# Freeze the seated character and change only the two groups of foreground lights.
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
q=$PWD/docs/evidence/2026-12-25-screens
py=$PWD/.venv/bin/python
if [[ ${1:-} == --recheck ]]; then
  r=$(realpath "${2:?supply an existing run directory}")
  cmp "$r/base/$p/artwork.svg" "$r/both/artwork.svg"
else
  mkdir -p .tmp
  r=$(mktemp -d "$PWD/.tmp/screens.XXXXXX")
  echo "$r"
  bash "$d/replay.sh" "$r/base" bankfront --prepare-only
  export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
  (
    cd "$r/base"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p"
  ) >"$r/tests.log" 2>&1 &
  suite=$!
  trap 'wait "$suite" || true' EXIT
  (
    cd "$r/base"
    PYTHONPATH=$PWD/$p:$PWD "$py" -B "$q/build.py" "$r"
  )
  wait "$suite"
  trap - EXIT
  mkdir "$r/both"
  cp "$r/base/$p/artwork.svg" "$r/both/"
fi
for v in bare knee hand both; do
  x=$r/$v
  if [[ ${1:-} != --recheck ]]; then
    for i in 1 2; do
      scripts/draw check "$x/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i" > "$x/check$i.log"
    done
  fi
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/artwork.svg" --joined > "$x/bundle.log"
  sha256sum "$x/check1/draft-fullres.png"
done
tail -5 "$r/tests.log"
"$py" "$q/verify.py" "$r"
"$py" "$q/clearance.py" "$r/both/artwork.svg"
