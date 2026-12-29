#!/bin/bash
set -eu
here=docs/evidence/2026-12-29-facet
out=$1
py=.venv/bin/python
pids=()
for pair in "$here/contact.py contact" "docs/evidence/2026-12-27-acting/range.py acting" "docs/evidence/2026-12-28-pitch/validate.py angles" "docs/evidence/2026-12-29-comb/outline.py outline" "docs/evidence/2026-12-29-bearing/eye.py eye"; do
    read -r script label <<<"$pair"
    "$py" -B "$script" --strict >"$out/$label" 2>&1 &
    pids+=($!)
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
exit "$failed"
