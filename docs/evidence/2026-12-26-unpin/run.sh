#!/bin/bash
# Pass a staged drape replay and an unused directory.
set -euo pipefail
s=$(realpath "$1")
c=$(realpath "$2")
mkdir "$c"
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
l=$PWD/docs/evidence/2026-12-26-unpin
py=$PWD/.venv/bin/python
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
(cd "$s"; PYTHONPATH="$s/$p:$s" "$py" -B "$l/unpin.py" "$c")
for key in plain light tie; do
    scripts/draw check "$c/$key.svg" --ref image.jpg --pane 1024 --outdir "$c/$key" >"$c/$key.log"
    sha256sum "$c/$key/draft-fullres.png"
done
