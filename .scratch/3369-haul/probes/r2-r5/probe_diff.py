#!/usr/bin/env python3
"""Probe: what changed on the paper between two shipped revisions, as regions?

    ../../.venv/bin/python probe_diff.py r1 r2

The SVG diff is unreadable at this size (thousands of path points move by a fraction of a pixel).
This prints the changed-pixel count, a bounding box and a coarse 40x44 cell map of where the changes
land, so a claim like "r2 fixed the load's end and nothing else" can be checked or refuted. Writes
nothing.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent


def load(tag):
    return np.array(Image.open(HERE / "evidence" / tag / "artwork.png").convert("RGB")).astype(int)


def main():
    a_tag = sys.argv[1] if len(sys.argv) > 1 else "r1"
    b_tag = sys.argv[2] if len(sys.argv) > 2 else "r2"
    a, b = load(a_tag), load(b_tag)
    d = np.any(a != b, axis=-1)
    n = int(d.sum())
    print(f"{a_tag} -> {b_tag}: {n} changed px of {d.size} ({100.0 * n / d.size:.3f} %)")
    if not n:
        return 0
    ys, xs = np.nonzero(d)
    print(f"bbox x {xs.min()}..{xs.max()}  y {ys.min()}..{ys.max()}")

    # coarse map: 20 px cells, '#' >= 25 % changed, '+' >= 3 %, '.' else
    cell = 20
    h, w = d.shape
    print("\ncell map (20 px cells; # >=25 %, + >=3 %):")
    header = "     " + "".join(str((x // cell) % 10) for x in range(0, w, cell))
    print(header)
    for cy in range(0, h, cell):
        row = []
        for cx in range(0, w, cell):
            frac = d[cy:cy + cell, cx:cx + cell].mean()
            row.append("#" if frac >= 0.25 else "+" if frac >= 0.03 else ".")
        print(f"{cy:4d} " + "".join(row))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
