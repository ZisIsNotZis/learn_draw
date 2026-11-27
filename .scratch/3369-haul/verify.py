#!/usr/bin/env python3
"""Entry point: rebuild this slice's shipped frame(s) and check them against the committed bytes.

    .venv/bin/python .scratch/3369-haul/verify.py

Three runs, each with its own exit condition:

 1. in place        — build into a temporary directory from this tree;
 2. clean room      — copy only build-haul.py, haul/ and vendor/ into an empty directory, run the
                      build there with the project's scripts/ nowhere on the path, and build again;
 3. no-rasteriser   — run the build with the SVG composer available and the rasteriser genuinely
                      unavailable: `ctypes.util.find_library` is made to return None, so the SVG is
                      written and the PNG step fails on the missing symbol.

Runs 1 and 2 must reproduce the committed SVG and PNG byte for byte. Run 3 must FAIL loudly (any
non-zero exit). A check that cannot tell a good build from a broken one is not a check, so the third
run is here to prove the first two are reading a real output and not a cached or stale file.

Which revision is checked: the LATEST one under evidence/ (r0, r1, ... in name order), because that
is the frame this tree's source builds. Every earlier revision is still checked for internal
consistency (its build-report must agree with its own files), so a stale report cannot hide.

Only the standard library plus this slice's own modules are used. `numpy` and `PIL` are needed by
the build (via `vendor/limb.py`) and by nothing in this file. The PNG is rasterised by librsvg-2
through cairo; no browser is involved and the build reads no image.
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
    """evidence/r0, evidence/r1, ... in numeric order."""
    dirs = [p for p in (HERE / "evidence").iterdir() if p.is_dir() and re.fullmatch(r"r\d+", p.name)]
    return sorted(dirs, key=lambda p: int(p.name[1:]))


def run_build(cwd, out):
    return subprocess.run([PY, "build-haul.py", "--out", str(out)], cwd=str(cwd),
                          capture_output=True, text=True)


def main():
    failures = []
    revs = revisions()
    if not revs:
        print("FAIL no evidence/rN directory: nothing to verify against")
        return 1
    shipped = revs[-1]

    # every revision must be self-consistent; the latest is the one the source must reproduce
    for rev in revs:
        report = json.loads((rev / "build-report.json").read_text(encoding="utf8"))
        if report.get("svg_sha256") != sha(rev / "artwork.svg"):
            failures.append(f"{rev.name}/build-report.json does not agree with its artwork.svg")
        if report.get("png_sha256") != sha(rev / "artwork.png"):
            failures.append(f"{rev.name}/build-report.json does not agree with its artwork.png")

    shipped_svg = sha(shipped / "artwork.svg")
    shipped_png = sha(shipped / "artwork.png")
    print(f"revisions {', '.join(r.name for r in revs)}; reproducing {shipped.name}")
    print(f"shipped svg {shipped_svg}\nshipped png {shipped_png}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # 1. in place
        out1 = tmp / "in-place"
        r = run_build(HERE, out1)
        print(f"[1] in place       exit {r.returncode}")
        if r.returncode != 0:
            failures.append("[1] build failed in place: " + (r.stderr or r.stdout)[-400:])
        else:
            for name, want in (("artwork.svg", shipped_svg), ("artwork.png", shipped_png)):
                got = sha(out1 / name)
                mark = "MATCH" if got == want else "MISMATCH"
                print(f"    {name:12s} {mark}")
                if got != want:
                    failures.append(f"[1] {name} differs from {shipped.name}/")

        # 2. clean room: shipped files are not copied, so a pass cannot come from them
        room = tmp / "clean-room"
        room.mkdir()
        shutil.copy2(HERE / "build-haul.py", room)
        for d in ("haul", "vendor"):
            shutil.copytree(HERE / d, room / d,
                            ignore=shutil.ignore_patterns("__pycache__"))
        if (room / "evidence").exists():
            failures.append("[2] the clean room contains evidence/: a pass could come from it")
        out2 = tmp / "clean-room-out"
        r = run_build(room, out2)
        print(f"[2] clean room     exit {r.returncode}")
        if r.returncode != 0:
            failures.append("[2] build failed in a clean directory: " + (r.stderr or r.stdout)[-400:])
        else:
            for name, want in (("artwork.svg", shipped_svg), ("artwork.png", shipped_png)):
                got = sha(out2 / name)
                mark = "MATCH" if got == want else "MISMATCH"
                print(f"    {name:12s} {mark}")
                if got != want:
                    failures.append(f"[2] {name} differs in the clean room")

        # 3. negative control: the same source with the rasteriser removed must fail
        env = dict(os.environ, HAUL_FORCE_NO_RASTERISER="1")
        out3 = tmp / "no-rasteriser"
        r = subprocess.run([PY, "build-haul.py", "--out", str(out3)], cwd=str(room),
                           capture_output=True, text=True, env=env)
        # print the build's own diagnosis, not just the exit code: the stack trace alone tells a
        # reader nothing about which dependency is missing or what to run next.
        LABELS = ("build-haul.py:", "is not available to this Python.", "  what went wrong",
                  "  written so far", "  whose problem", "  to fix", "    sudo",
                  "  then re-run", "  note", "                    it is verify.py")
        explained = [ln for ln in (r.stderr or "").splitlines() if ln.startswith(LABELS)]
        if explained:
            for ln in explained:
                print("    " + ln)
        else:
            print("    (the build printed no explanation; see its stderr below)")
            print("    " + ((r.stderr or r.stdout).strip().splitlines() or ["(no output)"])[-1][:200])
        print(f"[3] no rasteriser  exit {r.returncode} (must be non-zero)")
        if r.returncode == 0:
            failures.append("[3] the build succeeded with no rasteriser: the check proves nothing")
        elif (out3 / "artwork.png").exists():
            failures.append("[3] a PNG was written even though the rasteriser was missing")
        elif "librsvg" not in (r.stderr or ""):
            failures.append("[3] the build failed, but did not say that librsvg is what is missing -- "
                            "a reader cannot tell a missing library from a broken drawing")

    print()
    if failures:
        for f in failures:
            print("FAIL", f)
        return 1
    print(f"REPRODUCTION VERIFIED  {shipped.name}  svg {shipped_svg[:12]}…  png {shipped_png[:12]}…")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
