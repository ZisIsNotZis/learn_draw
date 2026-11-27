#!/usr/bin/env python3
"""Probe: do the two ENDS of the load close on a circle in the shipped pixels, r1 vs r2?

    ../../.venv/bin/python probe_ends.py

`probe_cap.py` measures the source's cap stations. This measures the render, because a cap can be
correct in centimetres and still be eaten by the ink backing, an occluder or an alias. For the
visible (right/lower) end it walks the pale mask's silhouette column by column and compares the
half-height to the circle a true round cap must have:
r(x) = sqrt(R^2 - (x - xc)^2) beyond the cap's centre.

Exit 1 if the shipped end sits outside that circle by more than 2 px (a tip). Writes nothing.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PALE = ((217, 211, 195), (206, 200, 185), (189, 178, 148), (184, 176, 144))


def pale_mask(im):
    m = np.zeros(im.shape[:2], bool)
    for c in PALE:
        m |= np.all(np.abs(im.astype(int) - np.array(c)) <= 3, axis=-1)
    return m


def cap_profile(path):
    im = np.array(Image.open(path).convert("RGB"))
    m = pale_mask(im)
    ys, xs = np.nonzero(m)
    x1 = int(xs.max())
    prof = {}
    for x in range(min(x1, im.shape[1] - 1), -1, -1):
        col = np.nonzero(m[:, x])[0]
        if len(col):
            prof[x] = (int(col.min()), int(col.max()), len(col))
    return prof, (int(xs.min()), int(ys.min()), x1, int(ys.max()))


def main():
    rows = []
    for tag in ("r1", "r2"):
        p = HERE / "evidence" / tag / "artwork.png"
        prof, bbox = cap_profile(p)
        if not prof:
            print(f"{tag}: no pale mass")
            return 1
        xs = sorted(prof)
        widest = max(prof[x][2] for x in xs)
        xc = max(x for x in xs if prof[x][2] >= widest * 0.92)
        cy = 0.5 * (prof[xc][0] + prof[xc][1])
        R = widest / 2.0
        print(f"{tag}: pale bbox {bbox}  widest column {widest} px at x={xc}  "
              f"cap centre y={cy:.1f}  R={R:.1f}")
        worst = 0.0
        for x in xs:
            dx = x - xc
            if dx <= 0 or dx > R:
                continue
            want = (R * R - dx * dx) ** 0.5
            worst = max(worst, prof[x][2] / 2.0 - want)
        print(f"     beyond the cap centre: worst column {worst:+.1f} px taller than the circle")
        rows.append((tag, round(worst, 1)))

    print(f"\nverdict: r1 {rows[0][1]:+.1f} px, r2 {rows[1][1]:+.1f} px "
          f"(positive = the outline grows past a circle: a tip at the end)")
    return 0 if abs(rows[1][1]) < 2.0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
