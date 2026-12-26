#!/bin/bash
# Supply an unused workspace. Both views are studies of action, not acceptance plates.
set -euo pipefail
unset PYTHONPATH
base=docs/evidence/2026-12-26
i=$base-plant
m=$base-gesture
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(realpath "$1")
mkdir "$r"
changes=("$base-vault/vault.patch" "$base-reach/reach.patch" "$base-drape/drape.patch" "$i/plant.patch")
bash "$m/replay.sh" "$r/plant" "${changes[@]}" >"$r/plant.log" &
job=$!
trap 'wait "$job" || true' EXIT
bash "$m/replay.sh" "$r/loose" "${changes[@]}" "$i/loose.patch" >"$r/loose.log"
trap - EXIT
wait "$job"
export PYTHONPATH="$r/plant/$p:$r/plant"
.venv/bin/python -B "$i/proof.py" >"$r/proof.log"
.venv/bin/python -B "$i/contact.py" "$r"
