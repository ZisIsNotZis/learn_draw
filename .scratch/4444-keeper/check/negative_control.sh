#!/usr/bin/env bash
# Gate 2 (PREREGISTRATION section 3): the negative control.
#
# A gate that has only ever been seen green is not evidence. This builds a twin of the
# delivered study with the split pin moved clear of the shaft, so the assembly is
# genuinely two pieces, and requires BOTH gates to go red on it.
#
# The twin is written to .tmp/ and never delivered, never shown to a reader: its only
# job is to prove the green on the real drawing means something.
#
# usage: negative_control.sh            (from anywhere; finds the pack itself)
set -uo pipefail

pkg=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
repo=$pkg
while [[ $repo != / ]]; do
    [[ -f $repo/scripts/draw ]] && break
    repo=$(dirname -- "$repo")
done

python=${PYTHON:-$repo/.venv/bin/python}
[[ -x $python ]] || python=$(command -v python3)

work=$(mktemp -d "${TMPDIR:-/tmp}/keeper-neg.XXXXXX")
trap 'rm -rf -- "$work"' EXIT

# The mutation: every cotter box shifts +70 units along x, which carries the split pin
# past the shaft's free end (x=14) and out to x=32..36 -- about 110 px of background at
# this scale. No other box changes, so a red result can only come from the separation.
#
# Measured on the way here: a +26 shift was NOT enough. It moved the blade to x -12..-8,
# which is still inside the shaft's own span (-57..14), so the twin remained one body and
# gate 1 stayed green. Gate 1 was right; the mutation was wrong. A mutation that leaves
# the pieces touching is not a negative control.
"$python" - "$pkg/art/keeper.yaml" "$work/keeper-split.yaml" <<'PY'
import sys, yaml
src, out = sys.argv[1], sys.argv[2]
spec = yaml.safe_load(open(src, encoding="utf-8"))
for label, box in spec["parts"]["cotter"]["boxes"].items():
    box["at"][0] += 70
yaml.safe_dump(spec, open(out, "w", encoding="utf-8"), sort_keys=True)
print(f"mutated: every cotter box +70 units in x -> {out}")
PY

"$python" "$repo/scripts/draw.py" assemble "$work/keeper-split.yaml" -o "$work/keeper-split.svg" >/dev/null || exit 1
# Render the twin at the same size as the delivered image.
: "${CHROME_HEADLESS_SHELL:=/home/z/.cache/hypermaker-chrome/chrome-headless-shell-linux64/chrome-headless-shell}"
export CHROME_HEADLESS_SHELL
"$python" "$repo/scripts/draw.py" render "$work/keeper-split.svg" --size 720x400 \
    -o "$work/keeper-split.png" >/dev/null || exit 1

status=0
echo '=== negative control: gate 1 (one body) must go RED ==='
if "$python" "$pkg/check/one_body.py" "$work/keeper-split.png" --bg '#e9edef'; then
    echo 'NEGATIVE CONTROL FAILED: the one-body gate passed a piece that is visibly split'
    status=1
fi

echo
echo '=== negative control: gate 3 (visible face) must go RED ==='
if "$python" "$pkg/check/visible_face.py" "$work/keeper-split.yaml"; then
    echo 'NEGATIVE CONTROL FAILED: the geometry gate passed a split pin that retains nothing'
    status=1
fi

echo
if [[ $status -eq 0 ]]; then
    echo 'NEGATIVE CONTROL OK: both gates went red on the deliberately split twin.'
else
    echo 'NEGATIVE CONTROL NOT ESTABLISHED: at least one gate stayed green on a broken twin.'
fi
exit $status
