#!/bin/bash
# Light streams are the last five screen passes, independent of every opaque surface.
set -euo pipefail
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for kind in plant loose; do
    src=$1/$kind/$p/artwork.svg
    out=$1/$kind-neutral
    test "$(grep -c 'mix-blend-mode:screen' "$src")" = 5
    sed '/mix-blend-mode:screen/d' "$src" >"$out.svg"
    scripts/draw check "$out.svg" --ref image.jpg --pane 1024 --outdir "$out" >"$out.log"
    sha256sum "$out/draft-fullres.png"
done
