#!/bin/bash
# Run from root with the Weight plate directory and a new output path.
set -euo pipefail
here=docs/evidence/2026-12-28-group
plate=$(realpath "$1")
out=$(realpath "$2")
echo "81ac8cf6435228944cb3838152e74905c3ae11bb1c6df9330876278ac2651cad  $plate/check1/draft-fullres.png" | sha256sum -c -
mkdir "$out"
.venv/bin/python "$here/layers.py" "$plate/repeat.svg" "$out"
ln -s "$plate/check1" "$out/72"
pids=()
for id in 43 58 16; do
    scripts/draw check "$out/$id.svg" --ref image.jpg --pane 1024 --outdir "$out/$id" >"$out/$id.log" 2>&1 &
    pids+=($!)
done
fail=0
for pid in "${pids[@]}"; do wait "$pid" || fail=1; done
if ((fail)); then exit 1; fi
.venv/bin/python docs/evidence/2026-12-26-masses/bridge.py "$out"/{43,58,16,72}/draft-fullres.png
