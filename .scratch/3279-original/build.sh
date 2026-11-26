#!/usr/bin/env bash
# Rebuild #3279 from an ordinary checkout or a plain copy of this directory.
#
# Portable by construction: this directory and limb.py's sibling-import are all it needs.
# The interpreter is taken from $PYTHON, else `python3`; the depth engine
# (scripts/vector_visibility.py) is found in the repo when present, else here.
#
#   ./build.sh                 rebuild into ./out       (the shipped frames' directory)
#   ./build.sh --outdir DIR    rebuild elsewhere      (leaves the shipped bytes untouched)
#   ./build.sh --verify        also run the receipts; exits non-zero on any mismatch
#
# Needs numpy, librsvg-2, cairo, gobject-2.0 on the machine.
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
# Pick an interpreter that can actually import numpy, rather than assuming one has it:
# $PYTHON first, then a repo venv beside us, then whatever `python3`/`python` resolve to.
PY=""
for cand in "${PYTHON:-}" "$DIR/../../.venv/bin/python" "$(command -v python3 || true)" "$(command -v python || true)"; do
  [ -n "$cand" ] || continue
  if "$cand" -c 'import numpy' >/dev/null 2>&1; then PY="$cand"; break; fi
done
if [ -z "$PY" ]; then
  printf 'build.sh: no interpreter with numpy found; set PYTHON=/path/to/python\n' >&2
  exit 3
fi
printf 'interpreter: %s\n' "$PY"

exec_py() { "$PY" "$@"; }

build() {
  local out="$1"
  exec_py "$DIR/plate1.py" --outdir "$out"
  exec_py "$DIR/plate2.py" --outdir "$out"
}

verify() {
  # One implementation only. This used to be an inline copy of the checks, and the two drifted
  # the same way every duplicated check does: both compared PNGs only and both treated a missing
  # shipped file as "nothing to compare" instead of a failure. verify.py now owns the receipts.
  "$PY" "$DIR/verify.py"
}

OUT="$DIR/out"; DO_VERIFY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --outdir) OUT="$2"; shift 2 ;;
    --verify) DO_VERIFY=1; shift ;;
    *) printf 'unknown argument: %s\n' "$1" >&2; exit 2 ;;
  esac
done

# ORDER MATTERS, and the order is the defect this used to have. `--verify` used to rebuild into
# ./out FIRST and then compare against ./out, so a deleted deliverable came back before it was
# looked for and the check reported PASS on an incomplete set. The check now runs against the
# shipped bytes as they are, and never writes into the shipped directory: if the set is short,
# that is the finding.
if [ "$DO_VERIFY" -eq 1 ]; then
  verify
  # A plain rebuild afterwards, into whatever --outdir asked for (./out by default). Skipped
  # under --verify, because a verification run is not a release step: it must leave the
  # artifacts exactly as it found them.
  printf 'shipped files left untouched by --verify\n'
else
  build "$OUT"
fi
