#!/usr/bin/env python3
"""Probe: the exact visible silhouette of ONE named piece, measured on the render.

    ../../.venv/bin/python probe_arm_px.py b-arm-near [more names...]

A colour mask inside a box cannot separate B's sleeve from B's jacket — they are the same swatch.
This builds the frame twice: once as shipped, once with the named piece(s) removed before the depth
pass, and diffs the two rasters. What differs IS that piece's visible area, so the width profile below
is the piece's own and nothing else.

A limb reads as a tube when the width stays near its nominal 2 x 4.8 cm = 25 px; it reads as a cape
when the width grows monotonically toward the shoulder. Writes only into a temp dir; nothing here is
saved into evidence/.
"""
import importlib.util
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "vendor"))


def load_build():
    spec = importlib.util.spec_from_file_location("build_haul", HERE / "build-haul.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def render(build, out):
    cel, _, _ = build.assemble()
    svg, _ = build.svg_of(cel)
    from limb import raster
    png = out / "artwork.png"
    out.mkdir(parents=True, exist_ok=True)
    raster(svg, png, build.W.PAPER_W, build.W.PAPER_H)
    return np.array(Image.open(png).convert("RGB")).astype(int)


def main():
    names = set(sys.argv[1:]) or {"b-arm-near"}
    build = load_build()
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        a = render(build, td / "a")
        orig = build.assemble

        def without():
            cel, x, y = orig()
            cel.faces = [f for f in cel.faces if f[2] not in names]
            return cel, x, y

        build.assemble = without
        b = render(build, td / "b")

    d = np.any(a != b, axis=-1)
    n = int(d.sum())
    print(f"pieces removed: {sorted(names)}")
    print(f"visible area {n} px of {d.size}")
    if not n:
        return 1
    ys, xs = np.nonzero(d)
    print(f"bbox x {xs.min()}..{xs.max()}  y {ys.min()}..{ys.max()}  "
          f"({xs.max() - xs.min() + 1} x {ys.max() - ys.min() + 1} px)")
    print("\nwidth profile, 4 px rows (a tube holds its width; a cape grows toward the shoulder):")
    for y in range(ys.min(), ys.max() + 1, 4):
        row = np.nonzero(d[y])[0]
        if len(row):
            print(f"  y={y:3d}  x {row.min():3d}..{row.max():3d}  span {row.max() - row.min() + 1:3d}"
                  f"  filled {len(row):3d}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
