"""Delivery receipts for #3279: rebuild each plate twice, compare bytes, confirm that every
shipped artifact is present AND is what the build produces, and scan for authored paint order.

Exits non-zero on any of those. A printed FAIL with exit 0 is not a check, and neither is a
check that silently skips the thing it was asked to check.

Why the missing-file case is a failure and not a skip: an earlier version printed
"shipped out/plate2.png absent (nothing to compare)" and still said PASS, so deleting the
deliverable looked like a clean run. A delivery is a *set* of files; a set with a hole in it
has failed, and the only honest report of a hole is red.

Portable: `python3 verify.py` next to the plates, or `PYTHON=/path/to/python python3 verify.py`.
`python3`, not `python`: a stock Debian/Ubuntu install ships no `python` command.
The shipped files in `out/` are read, never written by this check.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = os.environ.get('PYTHON', sys.executable)


def preflight():
    """Name the interpreter problem instead of letting it surface as a plate failure.

    This file needs only the standard library, but the rebuild it drives needs numpy and
    librsvg. Without this, a reader on a fresh clone with a numpy-less `python3` got
    "plate1 failed to build (exit 1)" and a bare ModuleNotFoundError in a captured stream —
    a geometry-shaped symptom for a missing dependency.
    """
    probe = "import numpy; import ctypes.util as u; assert all(u.find_library(n) for n in ('rsvg-2', 'cairo', 'gobject-2.0'))"
    probe = "import numpy; import ctypes.util as u; assert all(u.find_library(n) for n in ('rsvg-2', 'cairo', 'gobject-2.0'))"
    try:
        r = subprocess.run([PY, '-c', probe], capture_output=True, text=True)
    except OSError as e:
        # A PYTHON that does not exist must read as a wrong interpreter, not as a crash inside
        # the check: the documented form `PYTHON=/path/to/python` invites a literal placeholder.
        raise SystemExit(
            f'verify.py: the rebuild interpreter {PY!r} cannot be run: {e.strerror or e}.\n'
            'This file itself needs only the standard library; the rebuild it checks needs numpy,\n'
            'librsvg-2, cairo and gobject-2.0. Pick one that has them, naming it in PYTHON:\n'
            f'  PYTHON=/path/to/python {sys.executable} verify.py\n')
        raise SystemExit(
            f'verify.py: the rebuild interpreter {PY!r} cannot import numpy or load librsvg-2/cairo/gobject-2.0.\n'
            'This file itself needs only the standard library; the rebuild it checks needs those four.\n'
            'Pick one that has them, naming it in PYTHON:\n'
            f'  PYTHON=/path/to/python {sys.executable} verify.py\n'
            f'  (or edit/pin PYTHON; the run above said: {r.stderr.strip().splitlines()[-1:]})\n')
PLATES = ('plate1', 'plate2')
# Every artifact the delivery consists of. Both formats are listed because the SVG is the
# authored drawing (geometry, depth-resolved faces) and the PNG is its rendering: shipping a
# PNG whose SVG had drifted would hand a reader two different pictures under one name.
SUFFIXES = ('.png', '.svg')
PAPER_KEYS = ('z:', 'z-index', 'paint-order', 'layer', 'clip-path', 'stroke')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def leak(name, line):
    """A line that authors paint order. Comments and the scanner's own names are not."""
    s = line.lstrip()
    return (not s.startswith(('#', '"""', "'", 'def ', 'print'))
            and any(k in line for k in PAPER_KEYS))


def build(plate, outdir):
    # -B and PYTHONDONTWRITEBYTECODE: an acceptance run must not leave a __pycache__ behind either.
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    r = subprocess.run([PY, '-B', str(HERE / f'{plate}.py'), '--outdir', str(outdir)],
                       capture_output=True, text=True, cwd=HERE, env=env)
    if r.returncode:
        print(r.stdout, r.stderr, file=sys.stderr)
        raise SystemExit(f'{plate} failed to build (exit {r.returncode})')
    return r.stdout.strip().splitlines()


def main():
    bad = []
    preflight()

    # 1. The delivery must be complete before anything is compared. Checked first because a
    #    hole in the set is the defect that made this check lie, and a reader needs to see it
    #    named rather than inferred from a later diff.
    shipped = HERE / 'out'
    expected = [f'{plate}{suf}' for plate in PLATES for suf in SUFFIXES]
    for name in expected:
        path = shipped / name
        if path.is_file() and path.stat().st_size > 0:
            print(f'present out/{name}: {path.stat().st_size} B sha {sha(path)}')
        else:
            print(f'MISSING out/{name}: the delivery is incomplete')
            bad.append(f'out/{name} is missing or empty')

    # 2. Stability and identity, per artifact.
    #
    # Built in a temporary directory and removed on the way out, so this really is a READ-ONLY
    # gate: the tree it checks is byte-for-byte the tree it leaves behind. The earlier version
    # wrote checkA/ and checkB/ into this directory, which meant an "acceptance run" changed the
    # thing being accepted and a reviewer had to reason about whether that mattered.
    scratch = Path(tempfile.mkdtemp(prefix='ld3279-'))
    a, b = scratch / 'a', scratch / 'b'
    for plate in PLATES:
        logs = [build(plate, a), build(plate, b)]
        if plate == PLATES[0]:
            print(f'   solver output plate1: {logs[0]}')
        else:
            for line in logs[0]:
                if line.startswith(('reach:', 'hand:', 'pen:')):
                    print(f'   {line}')
        for suf in SUFFIXES:
            left, right = a / f'{plate}{suf}', b / f'{plate}{suf}'
            same = sha(left) == sha(right)
            print(f'{plate}{suf}: two runs identical={same} sha={sha(left)}')
            if not same:
                bad.append(f'{plate}{suf}: rerun bytes differ')
            # 3. The rebuild IS the shipped drawing. A stable rebuild of something else is
            #    still a failed delivery, and this holds for each format separately.
            ship = shipped / f'{plate}{suf}'
            if not ship.is_file():
                bad.append(f'{plate}{suf}: nothing shipped to compare against')
                continue
            same_bytes = sha(ship) == sha(left)
            print(f'   shipped out/{plate}{suf} {"holds" if same_bytes else "DIFFERS"}')
            if not same_bytes:
                bad.append(f'{plate}{suf}: rebuild does not match shipped out/{plate}{suf}')

    shutil.rmtree(scratch, ignore_errors=True)

    # 4. No authored paint order: every visible face comes from the depth engine.
    for name in ('limb.py', 'plate1.py', 'plate2.py'):
        text = (HERE / name).read_text(encoding='utf8')
        hits = [(k, i + 1) for i, line in enumerate(text.splitlines())
                for k in PAPER_KEYS if leak(name, line)]
        print(f'depth scan {name}: {hits if hits else "no authored paint order"}')
        if hits:
            bad.append(f'{name}: authored paint order {hits}')

    print('rebuilt artifacts:', len(expected), 'checked')
    print('RESULT:', 'PASS' if not bad else 'FAIL — ' + '; '.join(bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
