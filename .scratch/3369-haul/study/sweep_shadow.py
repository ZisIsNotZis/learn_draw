#!/usr/bin/env python3
"""How far must the cast shadow be moved before a reader can SEE it?

    .venv/bin/python study/sweep_shadow.py

The first attempt used dx,dy = 11,17 px and rendered 703 visible px on the stair and 2 px on the
wall. That sounds like "it worked"; it is not. The load is 63 px thick, so a copy of it displaced
17 px lies almost entirely UNDER the load and is covered by the load's own face (depth 20 against
the shadow's -33). The reader sees a sliver, not a shadow -- which is exactly the failure the
fragment study recorded twice: a weight cue placed where the object already is cannot be seen.

So this sweeps the offset and prints, for each one, how many pixels of the shadow's own tone
survive in the render. The number that matters is "does a reader get a band", not "did the code
call succeed", and the only way to know is to count the pixels that come out the other end.

Prints a table; builds nothing into evidence/.
"""
import hashlib
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
sys.path.insert(0, str(SLICE))
sys.path.insert(0, str(SLICE / "vendor"))
sys.dont_write_bytecode = True

from limb import raster  # noqa: E402

from haul import parts_load, swatch as P, world as W  # noqa: E402
from haul.figure import shade  # noqa: E402

_spec = importlib.util.spec_from_file_location("build_haul", SLICE / "build-haul.py")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

WALL_SH = shade(P.WALL, 0.90)
STAIR_SH = shade(P.STAIR_TREAD, 0.74)
OUT = HERE / "look" / "sweep"
OUT.mkdir(parents=True, exist_ok=True)


def run(dx, dy):
    parts_load.SHADOW_DX, parts_load.SHADOW_DY = dx, dy
    cel, _a, _b = B.assemble()
    svg, seen = B.svg_of(cel)
    png = OUT / f"s_{dx:.0f}_{dy:.0f}.png"
    raster(svg, png, W.PAPER_W, W.PAPER_H)
    a = np.array(Image.open(png).convert("RGB"))
    w = int(np.all(a == np.array(WALL_SH), axis=2).sum())
    s = int(np.all(a == np.array(STAIR_SH), axis=2).sum())
    return w, s, seen, hashlib.sha256(png.read_bytes()).hexdigest()


def main():
    print(f"{'dx':>4} {'dy':>4}  {'wall':>6} {'stair':>6}   total   paths")
    for dx, dy in ((11, 17), (8, 30), (6, 44), (4, 56), (2, 66), (0, 78)):
        w, s, seen, _h = run(dx, dy)
        print(f"{dx:>4} {dy:>4}  {w:>6} {s:>6}   {w + s:>6}   {seen:>5}")


if __name__ == "__main__":
    main()
