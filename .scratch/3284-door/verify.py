#!/usr/bin/env python3
"""Does this slice still build its own pictures? One command, no arguments, no browser.

    .venv/bin/python .scratch/3284-door/verify.py

Three builds into fresh temporary directories:

  1. the shipped frame, from this directory as it stands;
  2. the shipped frame, from a copy containing only `build-door.py`, `door/` and `vendor/` in an empty
     directory (no evidence, no prose, no `__pycache__`);
  3. the rejected follow-up frame, from `rejected/r34-src/`.

All three are hashed against the committed PNG/SVG (`evidence/r32/`, `rejected/r34/`), and the
shipped `build-report.json` fields are compared too. Exit 0 only if everything matches.

The second run is the one that matters: it is the check that the shipped picture does not depend on
anything here that is not source. r25 is why that check exists — a revision shipped with the knob
missing from the renderer while `build-report.json` went on reporting it, and no single command
noticed.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHIPPED = HERE / "evidence" / "r32"
REJECTED = HERE / "rejected" / "r34"
REJECTED_SRC = HERE / "rejected" / "r34-src"


def find_python():
    """The venv lives at the repository root; find it by walking up, not by counting parents."""
    for parent in HERE.parents:
        candidate = parent / ".venv" / "bin" / "python"
        if candidate.exists():
            return candidate
    return None


def sha(path):
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def run(py, build_dir, out_dir, label):
    r = subprocess.run([str(py), str(build_dir / "build-door.py"), "--out", str(out_dir)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        print(r.stderr[-2000:])
        raise SystemExit(f"build failed for {label} in {build_dir} (exit {r.returncode})")


def main():
    py = find_python()
    if py is None:
        raise SystemExit("no .venv/bin/python found at or above this directory — "
                         "create the venv at the repository root (uv venv .venv, then "
                         "uv pip install numpy)")
    want = {n: sha(SHIPPED / n) for n in ("artwork.svg", "artwork.png")}
    want_rejected = {n: sha(REJECTED / n) for n in ("artwork.svg", "artwork.png")}
    tmp = Path(tempfile.mkdtemp(prefix="door-verify-"))
    ok = True
    try:
        run(py, HERE, tmp / "in-place", "the shipped frame, in place")
        runs = {"shipped frame, from this directory": tmp / "in-place"}

        clean = tmp / "source-only"
        clean.mkdir()
        for name in ("build-door.py", "door", "vendor"):
            src = HERE / name
            (shutil.copytree if src.is_dir() else shutil.copy2)(src, clean / name)
        run(py, clean, tmp / "source-only-out", "the shipped frame, source only")
        runs["shipped frame, from a source-only copy in an empty directory"] = tmp / "source-only-out"

        run(py, REJECTED_SRC, tmp / "rejected", "the rejected frame")
        rejected_runs = {"rejected frame, from rejected/r34-src/": tmp / "rejected"}

        for label, out in runs.items():
            for name, expected in want.items():
                got = sha(out / name)
                good = got == expected
                ok &= good
                print(f"{'MATCH ' if good else 'DIFFER'}  {name}  {label}")
                if not good:
                    print(f"        expected {expected}\n        got      {got}")
        for label, out in rejected_runs.items():
            for name, expected in want_rejected.items():
                got = sha(out / name)
                good = got == expected
                ok &= good
                print(f"{'MATCH ' if good else 'DIFFER'}  {name}  {label}")
                if not good:
                    print(f"        expected {expected}\n        got      {got}")

        report = json.loads((runs["shipped frame, from this directory"] /
                             "build-report.json").read_text())
        shipped = json.loads((SHIPPED / "build-report.json").read_text())
        same = {k: report.get(k) == shipped.get(k) for k in shipped}
        for k, v in same.items():
            ok &= v
            print(f"{'MATCH ' if v else 'DIFFER'}  build-report.{k}")
        print(f"        {report.get('pieces')} pieces, {report.get('faces')} faces, "
              f"{report.get('visible_paths')} visible paths, {report.get('paper')}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("PASS — the source rebuilds evidence/r32/ and rejected/r34/ byte for byte" if ok
          else "FAIL — the source and the committed pictures disagree (details above)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
