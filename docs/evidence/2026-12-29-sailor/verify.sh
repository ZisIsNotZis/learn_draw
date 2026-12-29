#!/bin/bash
set -eu
out=$1
pids=()
for item in '16-ribbon/proof ribbon' '28-selvedge/turn wing' '28-response/path motion' '29-fork/arm grip' '29-fork/check wind' '28-thread/slice widths' '27-corner/probe locks'; do
    read -r script label <<<"$item"
    .venv/bin/python -B "docs/evidence/2026-12-$script.py" >"$out/$label" 2>"$out/$label.err" &
    pids+=($!)
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
exit "$failed"
