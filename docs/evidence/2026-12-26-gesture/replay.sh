#!/usr/bin/env bash
# From worktree root. Supply a new destination.
set -euo pipefail
unset PYTHONPATH
m=docs/evidence/2026-12-26-gesture
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
# Leave headless-shell discovery to scripts/renderer.py if full Chrome is absent.
if [[ -z ${CHROME_HEADLESS_SHELL:-} ]]; then
    for browser in ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome; do
        if [[ -x $browser ]]; then export CHROME_HEADLESS_SHELL="$browser"; fi
    done
fi
bash "$m/stage.sh" "$1"
z=$(realpath "$1")
for change in "${@:2}"; do
    patch --fuzz=0 -p1 -d "$z" <"$change"
done
(
    export PYTHONPATH="$z/$p:$z"
    "$py" -B "$m/smoke.py"
    "$py" -B docs/evidence/2026-12-24-grip/contact.py
    "$py" -B docs/evidence/2026-12-16-grasp/support.py --strict
) >"$z/geometry.log"
(
    cd "$z"
    test ! -e image.jpg
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" >build.log
)
(
    cd "$z"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p" >tests.log 2>&1
) &
tests=$!
trap 'wait "$tests" || true' EXIT
for i in 1 2; do
    scripts/draw check "$z/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$z/check$i" >"$z/check$i.log"
done
cmp "$z"/check{1,2}/draft-fullres.png
"$py" -B docs/evidence/2026-12-16-return/bundle.py "$z/check1" "$z/$p/artwork.svg" --joined
sha256sum "$z/check1/draft-fullres.png"
(
    cd "$z"
    "$py" -B "$p/source/build_full.py" --out repeat.svg --report repeat.json >repeat.log
    cmp "$p/artwork.svg" repeat.svg
    diff <(tail -n+3 "$p/build-report.json") <(tail -n+3 repeat.json)
)
trap - EXIT
wait "$tests"
