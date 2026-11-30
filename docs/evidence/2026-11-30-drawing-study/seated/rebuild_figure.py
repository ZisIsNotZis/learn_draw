#!/usr/bin/env python3
"""Rebuild the seated study from pinned local Git objects, without a network fetch."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

BASE = "93cd64d48a1ee744a7c1baf628f56e6ea2aa590b"
PUBLIC = "https://github.com/ZisIsNotZis/learn_draw.git"
SOURCE = Path(".scratch/35-r1-articulated-study/evidence/A-full-figure-v2/source")
RASTER = Path(".scratch/3966-figure/tools/raster_cpu.py")
HERE = Path(__file__).resolve().parent
FIGURE = HERE / "figure.py"
DIGESTS = {
    "artwork.svg": "0be3940bd3694d84cdff75752db3c52a705bedac11ae1c7e11e54b9b930c12fb",
    "artwork.png": "93328d7b80150c1277cf940ad6f83b25939f492b8848a37d449fa117f3b9468d",
}
C9X = {
    "R9_X0": "556", "R9_Y0": "884", "R9_YH": "880", "R9_X2": "980", "R9_Y2": "866",
    "R9_YB": "1252", "R9C_TOE": "1", "R9C_NTOEX": "588", "R9C_NTOEY": "1198",
    "R9C_FTOEX": "742", "R9C_FTOEY": "1210", "R9C_FAR_FILL": "#7f95b5", "R9E_SOLE": "1",
    "R9E_HEEL": "0", "R9F_FOOT": "1", "R9F_TOE": "22", "R9F_HEEL": "14", "R9F_H": "24",
}


def require(ok, problem):
    if not ok:
        raise SystemExit(f"Figure rebuild failed: {problem}")


def show(data):
    return data.decode(errors="replace").strip()


def capture(argv, *, cwd, env):
    return subprocess.run(argv, cwd=cwd, env=env, capture_output=True, timeout=30)


def materialize(repo, tree, env):
    def git(*args):
        return capture(["git", *args], cwd=repo, env=env)

    listed = git("ls-tree", "--full-tree", "-r", "-z", BASE, "--", SOURCE, "scripts", RASTER)
    require(listed.returncode == 0,
            f"pinned {BASE} is missing source tree objects. "
            f"Use --repo with a complete local copy of this commit (see README).\n{show(listed.stderr)}")
    sources = {}
    for record in listed.stdout.split(b"\0"):
        if not record:
            continue
        info, raw_path = record.split(b"\t", 1)
        path = Path(os.fsdecode(raw_path))
        if path.suffix != ".py" or path.is_relative_to("scripts/tests"):
            continue
        mode, kind, oid = info.split()
        require(mode in (b"100644", b"100755") and kind == b"blob", f"unexpected source entry: {path}")
        require(not path.is_absolute() and ".." not in path.parts, f"unexpected source path: {path}")
        sources[path] = oid.decode("ascii")
    require(len(sources) == 37 and {RASTER, SOURCE / "build_full.py", SOURCE / "full/figure.py"} <= sources.keys(),
            "pinned source list must contain 37 Python files, including the builder, figure and rasterizer")
    for path, oid in sorted(sources.items()):
        blob = git("cat-file", "blob", oid)
        require(blob.returncode == 0,
                f"missing local Git blob {oid} for {path}. "
                "Use --repo with a complete local copy of the pinned commit (see README). No fetch was attempted.")
        dst = tree / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(blob.stdout)
    print(f"Base {BASE}; materialized {len(sources)} Python files from local Git objects only", flush=True)


def check_source(repo, env):
    require(repo.is_dir(), f"checkout path does not exist: {repo}")
    state = capture(["git", "rev-parse", "--is-shallow-repository"], cwd=repo, env=env)
    require(state.returncode == 0,
            "cannot open a local Git checkout; if the package is outside learn_draw, pass "
            f"--repo /path/to/learn_draw.\n{show(state.stderr)}")
    base = capture(["git", "cat-file", "-t", BASE], cwd=repo, env=env)
    fetch = shlex.join(["git", "-C", str(repo), "fetch", PUBLIC, BASE])
    shallow = "shallow " if state.stdout.strip() == b"true" else ""
    require(base.returncode == 0 and base.stdout.strip() == b"commit",
            f"pinned public commit {BASE} is unavailable in this {shallow}Git checkout. No fetch was attempted.\n"
            f"Pass --repo for another local checkout, or fetch explicitly, then retry:\n  {fetch}")


def check_dependencies(env):
    py = capture([sys.executable, "-B", "-c",
                  "import sys, numpy, PIL; print(sys.version.split()[0], numpy.__version__, PIL.__version__)"],
                 cwd=HERE, env=env)
    install = shlex.join([sys.executable, "-m", "pip", "install", "numpy", "Pillow"])
    require(py.returncode == 0,
            f"this Python needs working NumPy and Pillow imports. Use a prepared environment or install them:\n"
            f"  {install}\n{show(py.stderr)}")
    print(f"Python / NumPy / Pillow: {show(py.stdout)}", flush=True)
    libs = capture([sys.executable, "-B", "-c", """
from ctypes import CDLL
from ctypes.util import find_library
for name in ('rsvg-2', 'cairo', 'glib-2.0', 'gobject-2.0'):
    try:
        lib = CDLL(find_library(name) or name)
        if name == 'rsvg-2':
            lib.rsvg_handle_get_intrinsic_size_in_pixels
    except (AttributeError, OSError) as exc:
        raise SystemExit(f'{name}: {exc}') from None
"""], cwd=HERE, env=env)
    require(libs.returncode == 0,
            "the CPU rasterizer needs loadable librsvg (2.52+), Cairo, GLib and GObject runtime libraries; "
            f"install them through your system package manager (see README).\n{show(libs.stderr)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, help="checkout containing the pinned objects (default: infer from script location)")
    ap.add_argument("--out", type=Path, required=True, help="new output directory (parent must exist)")
    args = ap.parse_args()
    out = args.out.resolve()
    repo = (args.repo or HERE).resolve()
    require(not out.exists() and out.parent.is_dir(), f"expected a new directory with an existing parent: {out}")
    require(sys.version_info >= (3, 11), "use Python 3.11+ (tested with CPython 3.14.10)")
    require(shutil.which("git"), "Git is not on PATH; install Git and retry")
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("R9", "PYTHON", "GIT_"))}
    env.update(C9X, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
               PYTHONHASHSEED="0", PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1",
               GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="", GIT_NO_REPLACE_OBJECTS="1",
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    check_source(repo, env)
    check_dependencies(env)

    scratch = HERE / ".tmp"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="seated-rc-", dir=scratch) as tmp:
        tree = Path(tmp)
        materialize(repo, tree, env)
        shutil.copyfile(FIGURE, tree / SOURCE / "full/figure.py")
        print(f"Overlay figure.py SHA-256 {hashlib.sha256(FIGURE.read_bytes()).hexdigest()}", flush=True)
        subprocess.run([sys.executable, "-B", str(SOURCE / "build_full.py"), "--out", "artwork.svg",
                        "--report", "build-report.json"], cwd=tree, env=env, check=True, timeout=240)
        report = json.loads((tree / "build-report.json").read_text())
        feet = {"A-foot-near", "A-foot-far"}
        require(not report["missing_objects"] and not report["undeclared_parts"]
                and feet <= set(report["parts"]), "construction inventory is not complete for both shoes")
        require(report["objects"] == 33, "expected the shoes to have their own object group")
        svg = ET.parse(tree / "artwork.svg")
        require(feet <= {node.get("data-part") for node in svg.iter()
                         if node.tag.endswith("}path") and node.get("d") and node.get("fill") not in (None, "none")},
                "SVG lacks visible fills for both shoes")
        subprocess.run([sys.executable, "-B", str(RASTER), "artwork.svg", "artwork.png"],
                       cwd=tree, env=env, check=True, timeout=120)
        for name, expected in DIGESTS.items():
            got = hashlib.sha256((tree / name).read_bytes()).hexdigest()
            print(f"{got}  {name}")
            require(got == expected, f"{name} differs from c9x (expected {expected}); see README on renderer versions")
        out.mkdir()
        for name in (*DIGESTS, "build-report.json"):
            shutil.copyfile(tree / name, out / name)
    print("PASS: c9x SVG/PNG byte-identical, both shoes declared and visible")


if __name__ == "__main__":
    try:
        main()
    except subprocess.TimeoutExpired as exc:
        require(False, f"{exc.cmd[0]} timed out after {exc.timeout} s")
    except subprocess.CalledProcessError as exc:
        require(False, f"{Path(exc.cmd[2]).name} exited {exc.returncode}; see its output above")
    except OSError as exc:
        require(False, str(exc))
