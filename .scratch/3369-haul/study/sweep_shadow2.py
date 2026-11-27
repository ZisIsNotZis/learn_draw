#!/usr/bin/env python3
"""Sweep the cast shadow's TONE and offset together, and count what a reader can see.

    .venv/bin/python study/sweep_shadow2.py

The first sweep varied only the offset and found that at (0,78) 15,532 px of shadow render. Those
pixels are not a shadow: the tone was shade(STAIR_TREAD, 0.74) = (92,89,81), which is LIGHTER than
the flight's own dark mass (63,61,56) and almost the same value as the tread tops (125,120,109) it is
supposed to darken. So the "shadow" read as a second pale-grey object floating behind the load --
visible, and wrong.

A shadow has to be darker than the surface it falls on, and still legible against the darkest thing
near it. This sweep holds the offset at the two most plausible values and walks the tone, printing
how many px survive AND the mean value of the shadow tone, so a light-on-dark mistake cannot hide
inside a pixel count again.
"""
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

OUT = HERE / "look" / "sweep2"
OUT.mkdir(parents=True, exist_ok=True)

SURF = {"tread": (125, 120, 109), "riser": (63, 61, 56), "wall": (93, 98, 92)}


def run(dx, dy, k_stair, k_wall):
    parts_load.SHADOW_DX, parts_load.SHADOW_DY = dx, dy
    parts_load.SHADOW_K_STAIR, parts_load.SHADOW_K_WALL = k_stair, k_wall
    cel, _a, _b = B.assemble()
    svg, _seen = B.svg_of(cel)
    png = OUT / f"s_{dx:.0f}_{dy:.0f}_{k_stair:.2f}.png"
    raster(svg, png, W.PAPER_W, W.PAPER_H)
    a = np.array(Image.open(png).convert("RGB"))
    # shade() returns a HEX STRING; the render will hold those bytes, so compare and average in
    # hexadecimal-decoded form. (The first version summed the string and averaged its characters.)
    def rgb(code):
        return tuple(int(code[i:i + 2], 16) for i in (1, 3, 5))

    st = rgb(shade(P.STAIR_TREAD, k_stair))
    wl = rgb(shade(P.WALL, k_wall))
    ns = int(np.all(a == np.array(st), axis=2).sum())
    nw = int(np.all(a == np.array(wl), axis=2).sum())
    return ns, nw, st, sum(st) / 3.0


def main():
    print(f"{'dx':>3} {'dy':>3} {'k_st':>5} {'stair tone':>16} {'lum':>5} {'px':>6} {'wall px':>7}")
    for dy in (44, 56):
        for k in (0.74, 0.62, 0.50, 0.42):
            ns, nw, st, lum = run(5, dy, k, 0.80)
            print(f"{5:>3} {dy:>3} {k:>5.2f} {str(st):>16} {lum:>5.0f} {ns:>6} {nw:>7}")
    print("\nreference surfaces:", SURF)


if __name__ == "__main__":
    main()
