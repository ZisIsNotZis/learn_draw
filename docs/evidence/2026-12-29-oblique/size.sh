#!/bin/bash
set -euo pipefail
out=$(realpath "$2")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
here=docs/evidence/2026-12-29-oblique
export PYTHONPATH="$out/$p:$(realpath "$1")"
pids=()
for id in 37 85 46; do
    (
        .venv/bin/python -B "$here/size.py" "$id" "$out" --strict >"$out/$id.build" &&
        scripts/draw check "$out/$id.svg" --ref image.jpg --pane 1024 --outdir "$out/$id" >"$out/$id.log"
    ) &
    pids+=($!)
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
((failed==0)) || exit 1
.venv/bin/python "$here/windows.py" "$out"
(cd "$out" && sha256sum -c "$OLDPWD/$here/SHA256SUMS")
