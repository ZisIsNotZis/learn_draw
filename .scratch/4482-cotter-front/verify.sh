#!/usr/bin/env bash
# #4482 verification: rebuild the shipped artifacts from art/keeper2.yaml alone, check both
# gates, and prove the negative control really goes red. Exit 0 only if every step passes.
#
# usage: verify.sh            (from anywhere inside the checkout)
#        CHROME_HEADLESS_SHELL=/path/to/chrome-headless-shell verify.sh
#        PYTHON=/path/to/python verify.sh
set -u

here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../.." && pwd)
art="$here/art"
work=$(mktemp -d "${TMPDIR:-/tmp}/4482-verify.XXXXXX")
trap 'rm -rf "$work"' EXIT

PYTHON=${PYTHON:-$root/.venv/bin/python}
if ! "$PYTHON" -c 'import numpy, PIL, yaml' 2>/dev/null; then
    echo "FAIL: PYTHON=$PYTHON cannot import numpy/PIL/yaml; set PYTHON to one that can"
    exit 1
fi

fails=0
ok()  { echo "OK  $*"; }
bad() { echo "FAIL $*"; fails=$((fails + 1)); }

sha() { "$PYTHON" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }

cd "$root" || exit 1

# 1. rebuild SVG from the YAML as written (no re-serialization: key order changes pixels)
if "$PYTHON" scripts/draw.py assemble "$art/keeper2.yaml" -o "$work/rebuild.svg" >"$work/assemble.log" 2>&1; then
    if [ "$(sha "$work/rebuild.svg")" = "$(sha "$art/keeper2.svg")" ]; then
        ok "SVG byte-identical  $(sha "$art/keeper2.svg" | cut -c1-16)…"
    else
        bad "SVG differs from art/keeper2.svg"
    fi
else
    bad "assemble failed: $(tail -2 "$work/assemble.log")"
fi

# 2. render it
if [ -n "${CHROME_HEADLESS_SHELL:-}" ]; then export CHROME_HEADLESS_SHELL; fi
if "$PYTHON" scripts/draw.py render "$work/rebuild.svg" -o "$work/rebuild.png" --size 720x400 >"$work/render.log" 2>&1; then
    if [ "$(sha "$work/rebuild.png")" = "$(sha "$art/keeper2.png")" ]; then
        ok "PNG byte-identical  $(sha "$art/keeper2.png" | cut -c1-16)…"
    else
        bad "PNG differs from art/keeper2.png (renderer/parameter dependent: see README)"
    fi
else
    bad "render failed: $(tail -2 "$work/render.log")"
fi

# 3. both gates on the delivered artifact
g1=$("$PYTHON" .scratch/4444-keeper/check/one_body.py "$art/keeper2.png" --bg "#e9edef" 2>&1); r1=$?
g3=$("$PYTHON" .scratch/4444-keeper/check/visible_face.py "$art/keeper2.yaml" 2>&1); r3=$?
if [ $r1 -eq 0 ] && [ $r3 -eq 0 ]; then
    ok "gates green (gate1 1 body, gate3 0 failure(s))"
else
    bad "gates not green: gate1=$r1 gate3=$r3"
    printf '%s\n' "$g1" "$g3" | grep '^FAIL' || true
fi

# 4. negative control: legs pulled back into the shaft must go red, on the two named assertions
"$PYTHON" - "$art/keeper2.yaml" "$work/neg.yaml" <<'PY'
import sys, yaml
spec = yaml.safe_load(open(sys.argv[1]))
b = spec["parts"]["cotter"]["boxes"]
b["leg_up"]["at"] = [-40, 6.5, -3.0]
b["leg_dn"]["at"] = [-40, 6.5, -3.0]
yaml.safe_dump(spec, open(sys.argv[2], "w"), sort_keys=False)
PY
g3n=$("$PYTHON" .scratch/4444-keeper/check/visible_face.py "$work/neg.yaml" 2>&1); r3n=$?
named=$(printf '%s\n' "$g3n" | grep -c '^FAIL .*lies outside the shaft')
if [ $r3n -ne 0 ] && [ "$named" -eq 2 ] && printf '%s\n' "$g3n" | grep -q '2 failure(s)'; then
    ok "negative control N1 red: 2 failure(s), both \`lies outside the shaft\`"
else
    bad "negative control N1 did not go red as specified (exit=$r3n, named=$named)"
fi

echo
if [ "$fails" -eq 0 ]; then
    echo "VERIFY PASS"
    exit 0
fi
echo "VERIFY FAIL: $fails problem(s)"
exit 1
