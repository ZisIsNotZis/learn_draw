#!/bin/bash
set -euo pipefail
here=docs/evidence/2026-12-29-sidelong
out=$1
pids=()
for id in 36 91 54; do
    (
        .venv/bin/python -B "$here/build.py" "$id" "$out" --strict >"$out/$id.build"
        scripts/draw check "$out/$id.svg" --ref image.jpg --pane 1024 --outdir "$out/$id" >"$out/$id.log"
    ) &
    pids+=($!)
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
exit "$failed"
