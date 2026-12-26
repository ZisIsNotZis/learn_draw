#!/bin/bash
# From worktree root with an unused directory.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
i=docs/evidence/2026-12-26-poise
d=docs/evidence/2026-12-26-rake
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
patches=(docs/evidence/2026-12-26-vault/vault.patch "$i/poise.patch" "$d/cap.patch")
bash "$m/replay.sh" "$r/cap" "${patches[@]}" >"$r/cap.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/bib" "${patches[@]}" "$d/bib.patch" >"$r/bib.log"
trap - EXIT
wait "$job"
for k in cap bib; do
    export PYTHONPATH="$r/$k/$p:$r/$k"
    py=.venv/bin/python
    "$py" -B "$d/arm.py" >"$r/$k/arm.log"
    "$py" -B docs/evidence/2026-12-24-rib/section.py >"$r/$k/rib.log"
    # Reuse the seam and clearance proof with the actual yoke row.
    row=12
    if [[ $k == bib ]]; then row=10; fi
    sed -e "s/grid\\[12\\]/grid[$row]/" \
        -e "s@Path(__file__).resolve().parents\\[1\\]@Path('docs/evidence')@" \
        -e '/^# Straddle/,$d' docs/evidence/2026-12-24-blousing/proof.py |
        "$py" -B - >"$r/$k/front.log"
    "$py" -B "$d/stations.py"
done
