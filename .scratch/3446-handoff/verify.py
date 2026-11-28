#!/usr/bin/env python3
"""Entry point: rebuild this slice's shipped frame(s) and check them against the committed bytes.

    .venv/bin/python .scratch/3446-handoff/verify.py

Four steps, each with its own exit condition:

 1. in place     — build into a temporary directory from this tree;
 2. clean room   — copy only `build-handoff.py`, `handoff/` and `vendor/` into an empty directory and
                   build there, with the project's own `scripts/` nowhere on the path;
 3. no raster    — build again with the SVG composer available and the rasteriser genuinely
                   unavailable (`ctypes.util.find_library` returns None), which must FAIL.
 4. geometry     — check measurable geometry on the shipped PNG with `probes/ledger.py`.
                   Interpretation is recorded separately in the blind reader notes.

Runs 1 and 2 must reproduce the committed SVG and PNG byte for byte. Run 3 must exit non-zero and
write no PNG. A check that cannot tell a good build from a broken one is not a check, so the third
run is here to prove the first two are reading a real output and not a cached file.

`ledger.py` imports nothing from `handoff/`, so step 4 cannot be satisfied by a change to the source
that the instrument does not see. It needs `PIL` and `numpy`; if those are missing step 4 FAILS
rather than being skipped — an unmeasured claim is not a verified one.

Every earlier revision under `evidence/` is also checked against its own `build-report.json`, so a
stale report cannot hide.

The picture is drawn by the project's own depth engine (`vendor/vector_visibility`) and rasterised by
librsvg-2 through cairo (`vendor/limb.raster`). No browser is involved, no image is read on the way
in, and `numpy` is the only third-party import.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def revisions():
    d = HERE / "evidence"
    if not d.is_dir():
        return []
    dirs = [p for p in d.iterdir() if p.is_dir() and re.fullmatch(r"r\d+", p.name)]
    return sorted(dirs, key=lambda p: int(p.name[1:]))


def run_build(cwd, out, env=None):
    e = dict(os.environ)
    e["PYTHONDONTWRITEBYTECODE"] = "1"
    if env:
        e.update(env)
    return subprocess.run([PY, "build-handoff.py", "--out", str(out)], cwd=str(cwd),
                          capture_output=True, text=True, env=e)


def main():
    failures = []
    revs = revisions()
    if not revs:
        print("FAIL no evidence/rN directory: nothing to verify against")
        return 1
    shipped = revs[-1]

    for rev in revs:
        report = json.loads((rev / "build-report.json").read_text(encoding="utf8"))
        if report.get("svg_sha256") != sha(rev / "artwork.svg"):
            failures.append(f"{rev.name}/build-report.json does not agree with its artwork.svg")
        if report.get("png_sha256") != sha(rev / "artwork.png"):
            failures.append(f"{rev.name}/build-report.json does not agree with its artwork.png")

    shipped_svg, shipped_png = sha(shipped / "artwork.svg"), sha(shipped / "artwork.png")
    print(f"revisions {', '.join(r.name for r in revs)}; reproducing {shipped.name}")
    print(f"shipped svg {shipped_svg}\nshipped png {shipped_png}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # 1. in place
        out1 = tmp / "in-place"
        r = run_build(HERE, out1)
        if r.returncode != 0:
            failures.append(f"[1] build failed (exit {r.returncode}): {r.stderr.strip()[:400]}")
        else:
            ok_svg = sha(out1 / "artwork.svg") == shipped_svg
            ok_png = sha(out1 / "artwork.png") == shipped_png
            print(f"[1] in place   svg {'MATCH' if ok_svg else 'MISMATCH'}  "
                  f"png {'MATCH' if ok_png else 'MISMATCH'}")
            if not (ok_svg and ok_png):
                failures.append("[1] the tree does not reproduce the shipped bytes")

        # 2. clean room: only what the build needs, nothing of the project's own tooling
        room = tmp / "clean"
        room.mkdir()
        shutil.copy2(HERE / "build-handoff.py", room / "build-handoff.py")
        for d in ("handoff", "vendor"):
            shutil.copytree(HERE / d, room / d,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        out2 = tmp / "clean-out"
        r = run_build(room, out2)
        if r.returncode != 0:
            failures.append(f"[2] clean-room build failed (exit {r.returncode}): "
                            f"{r.stderr.strip()[:400]}")
        else:
            ok_svg = sha(out2 / "artwork.svg") == shipped_svg
            ok_png = sha(out2 / "artwork.png") == shipped_png
            print(f"[2] clean room svg {'MATCH' if ok_svg else 'MISMATCH'}  "
                  f"png {'MATCH' if ok_png else 'MISMATCH'}")
            if not (ok_svg and ok_png):
                failures.append("[2] a tree of only build-handoff.py + handoff/ + vendor/ builds "
                                "something else: the slice depends on a file it does not ship")

        # 3. negative control: the rasteriser must be genuinely unavailable
        out3 = tmp / "no-raster"
        r = run_build(HERE, out3, env={"HANDOFF_FORCE_NO_RASTERISER": "1"})
        wrote_png = (out3 / "artwork.png").exists()
        if r.returncode == 0:
            failures.append("[3] with the rasteriser removed the build still exited 0")
        elif wrote_png:
            failures.append("[3] with the rasteriser removed a PNG was written anyway")
        elif not (out3 / "artwork.svg").is_file() or "CANNOT MAKE THE PNG" not in r.stderr:
            failures.append("[3] build did not reach the expected missing-rasteriser failure")
        else:
            print(f"[3] no rasteriser exit {r.returncode} (must be non-zero), no PNG written")

    # 4. Check the measured pixel geometry independently of the builder.
    r = subprocess.run([PY, str(HERE / "probes" / "ledger.py"), str(shipped)], cwd=str(HERE),
                       capture_output=True, text=True,
                       env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    rows = [ln for ln in r.stdout.splitlines() if ln.startswith(("  PASS", "  FAIL"))]
    passes = sum(ln.startswith("  PASS") for ln in rows)
    # r29: THE COUNT IS DERIVED, NOT TYPED. It was `need = 9` for two revisions after the ledger
    # had 6 rows, so step 4 could not pass whatever the picture looked like and the entry point was
    # red for reasons that had nothing to do with the drawing. A hand-maintained row count is the
    # same class of defect as the dead finger constants in checks.py: a number that describes a
    # previous revision. `ledger.py` now prints its own row names, and all of them must PASS. A row
    # that disappears is a FAILED gate, not a smaller requirement, because the expected set is
    # pinned here by name.
    need_names = (
        "carrier far hand", "carrier near hand", "carrier sleeve", "carrier off face",
        "receiver palm", "saddle gap",
    )
    # the name field is printed with `{name:15s}`, so a two-word name cannot be recovered by
    # splitting on whitespace: parse it as "the longest expected name this row starts with".
    seen = set()
    for ln in rows:
        body = ln.strip()[4:].strip()          # drop "PASS" / "FAIL" and the padding after it
        for n in need_names:
            if body.startswith(n):
                seen.add(n)
                break
    missing = [n for n in need_names if n not in seen]
    if missing:
        failures.append(f"[4] ledger no longer reports {missing}: a row that vanishes is a gate "
                        f"that stopped testing")
    need = len(need_names)
    if r.returncode != 0 or passes != need:
        print(f"[4] geometry     ledger exit {r.returncode}, {passes}/{need} rows PASS on "
              f"{shipped.name} (must be 0 and {need})")
        for ln in (rows or r.stdout.strip().splitlines()[-8:]):
            failures.append(f"[4] {ln.strip()}")
        for ln in r.stderr.strip().splitlines()[-3:]:
            failures.append(f"[4] ledger stderr: {ln.strip()}")
    else:
        print(f"[4] geometry     {need}/{need} rows PASS on {shipped.name} "
              f"(probes/ledger.py, exit 0)")

    if failures:
        print("\nREPRODUCTION FAILED")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"\nREPRODUCTION VERIFIED  {shipped.name}  png {shipped_png}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
