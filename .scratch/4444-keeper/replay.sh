#!/usr/bin/env bash
# Replay for #4444 "visible keeper".
#
# Default: replay against THIS working tree (the checkout that encloses the pack).
# --tracked-only: `git archive HEAD` into a disposable tree, copy the pack in at the same
#          relative path, and run the SAME checks there -- every line of toolchain code
#          comes from the export, none from the working tree. PREREGISTRATION §6 asks for
#          exactly this: exit 0 and a byte-identical SVG from tracked files only.
#
# Why the pack is copied into the export: §6 attaches the pack to a tracked checkout, and
# while a pack is being authored it is not yet in HEAD. "Tracked files only" therefore
# means HEAD plus this one path, not HEAD alone.
#
# Environment the host must supply (these are not tracked files):
#   PYTHON                interpreter with numpy/PIL/yaml (a tracked checkout has no .venv)
#   CHROME_HEADLESS_SHELL renderer binary
#
# usage: replay.sh [--tracked-only]
set -uo pipefail

want_tracked=0
[[ ${1:-} == --tracked-only ]] && want_tracked=1

pkg=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
repo=$pkg
while [[ $repo != / ]]; do
    [[ -f $repo/scripts/draw ]] && break
    repo=$(dirname -- "$repo")
done
if [[ ! -f $repo/scripts/draw ]]; then
    echo "FAIL: cannot find the enclosing checkout (no scripts/draw above $pkg)"
    exit 1
fi

# The renderer needs an explicit binary on this host.
: "${CHROME_HEADLESS_SHELL:=/home/z/.cache/hypermaker-chrome/chrome-headless-shell-linux64/chrome-headless-shell}"
export CHROME_HEADLESS_SHELL

python=${PYTHON:-$repo/.venv/bin/python}
if [[ ! -x $python ]]; then
    echo "FAIL: no interpreter with numpy/PIL/yaml ($python missing; set PYTHON=...)"
    exit 1
fi
# Child scripts read PYTHON too; without this the export falls back to a bare python3.
export PYTHON=$python

work=$(mktemp -d "${TMPDIR:-/tmp}/keeper-replay.XXXXXX")
trap 'rm -rf -- "$work"' EXIT

fail=0
note() { printf '%s\n' "$*"; }
bad()  { printf 'FAIL: %s\n' "$*"; fail=1; }

# toolroot holds scripts/; pack holds the deliverable. They coincide in worktree mode and
# both point into the export in tracked-only mode.
toolroot=$repo
pack=$pkg

if [[ $want_tracked -eq 1 ]]; then
if [[ $want_tracked -eq 1 ]]; then
    rev=${REV:-HEAD}
    note "=== tracked-only mode: export $rev into a disposable tree ==="
    rel=$(cd "$pkg" && realpath --relative-to="$repo" .)
    git -C "$repo" archive "$rev" | tar -x -C "$work" \
        || { echo "FAIL: git archive $rev failed"; exit 1; }
    note "exported $(find "$work" -type f | wc -l) tracked files ($rev=$(git -C "$repo" rev-parse --short "$rev"))"

    # The pack comes from the COMMIT, never from the working tree. Copying it across with
    # rsync would make every later line a statement about local bytes that happen to sit
    # next to the checkout, which is not what "tracked files only" means. If the pack is
    # not in the commit there is nothing to test, and saying so is the honest answer.
    if ! git -C "$repo" cat-file -e "$rev:$rel" 2>/dev/null; then
        echo "FAIL: $rel is not in commit $rev -- the pack is not tracked, so §6 cannot be tested"
        echo "  (replay.sh default mode still works in a working tree)"
        exit 1
    fi
    git -C "$repo" archive "$rev" -- "$rel" | tar -x -C "$work" \
        || { echo "FAIL: could not extract $rel from commit $rev"; exit 1; }
    note "pack taken from the commit at $rel ($(find "$work/$rel" -type f | wc -l) files)"

    toolroot=$work
    pack=$work/$rel

    if [[ ! -f $toolroot/scripts/assemble.py ]]; then
        echo "FAIL: scripts/assemble.py is absent from the tracked tree"
        echo "  PREREG §6 CANNOT be met: the tracked checkout has no assembler."
        "$python" "$toolroot/scripts/draw.py" assemble "$pack/art/keeper.yaml" -o "$work/x.svg" 2>&1 | sed 's/^/  /'
        exit 1
    fi
fi

    toolroot=$work
    pack=$work/$rel

    if [[ ! -f $toolroot/scripts/assemble.py ]]; then
        echo "FAIL: scripts/assemble.py is absent from the tracked tree"
        echo "  PREREG §6 CANNOT be met: the tracked checkout has no assembler."
        "$python" "$toolroot/scripts/draw.py" assemble "$pack/art/keeper.yaml" -o "$work/x.svg" 2>&1 | sed 's/^/  /'
        exit 1
    fi
fi

# --- 1. rebuild the SVG from the study and demand byte identity -----------------
note "=== rebuild: art/keeper.yaml -> SVG ==="
note "    toolchain: $toolroot/scripts/draw.py"
"$python" "$toolroot/scripts/draw.py" assemble "$pack/art/keeper.yaml" -o "$work/rebuild.svg" \
    || { bad "draw assemble failed"; exit 1; }
if cmp -s "$pack/art/keeper.svg" "$work/rebuild.svg"; then
    note "OK  SVG byte-identical  $(sha256sum "$work/rebuild.svg" | cut -c1-16)…"
else
    bad "SVG differs from art/keeper.svg"
    cmp "$pack/art/keeper.svg" "$work/rebuild.svg" | sed 's/^/  /'
fi

# --- 2. render at 1:1 and compare (same host, same parameters only) ------------
note "=== render: 720x400, 1:1 ==="
"$python" "$toolroot/scripts/draw.py" render "$work/rebuild.svg" --size 720x400 \
    -o "$work/rebuild.png" || { bad "draw render failed"; exit 1; }
if cmp -s "$pack/art/keeper.png" "$work/rebuild.png"; then
    note "OK  PNG byte-identical  $(sha256sum "$work/rebuild.png" | cut -c1-16)…"
else
    # PREREG §6: PNG identity is only promised for this host with these parameters.
    note "NOTE PNG differs from art/keeper.png (only same-host/same-params identity was"
    note "     ever claimed; a different Chrome build will not match). Not counted as a failure."
fi

# --- 3. gate 1: one connected body in the pixels -------------------------------
note "=== gate 1: one body (pixels) ==="
"$python" "$pack/check/one_body.py" "$pack/art/keeper.png" --bg '#e9edef' \
    || bad "gate 1 went red on the delivered image"

# --- 4. gate 3: the retaining face is visible (geometry) -----------------------
note "=== gate 3: visible face (from YAML) ==="
"$python" "$pack/check/visible_face.py" "$pack/art/keeper.yaml" \
    || bad "gate 3 went red on the delivered study"

# --- 5. gate 2: the negative control must really go red -----------------------
note "=== gate 2: negative control (both gates must fail on a split twin) ==="
bash "$pack/check/negative_control.sh" > "$work/neg.log" 2>&1
status=$?
sed 's/^/  /' "$work/neg.log" | tail -6
if [[ $status -ne 0 ]]; then
    bad "negative control did not behave (exit $status)"
else
    note "OK  negative control red on both gates"
fi

note ""
if [[ $fail -eq 0 ]]; then
    note "REPLAY PASS: byte-identical rebuild, gates green, negative control red."
    note "Scope: this proves the drawing and the gates reproduce, NOT that a reader can"
    note "read the keeper. Both blind reads are FAIL-SLIP -- see RESULT.md §1-§2."
    if [[ $want_tracked -eq 1 ]]; then
        note "PREREG §6 tracked-only clause: MET in this run (tracked files + this pack only)."
    else
        note "Worktree mode. PREREG §6 is exercised by: replay.sh --tracked-only"
    fi
    exit 0
fi
note "REPLAY FAIL: see the FAIL lines above."
exit 1
