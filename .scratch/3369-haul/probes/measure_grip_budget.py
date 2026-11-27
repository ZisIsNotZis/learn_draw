"""Why no reader sees the hand enclose the edge: measure the thickness budget at each grip.

The claim under test: a hand encloses an edge only if part of it is visible on BOTH sides of the
thing it wraps. This measures, per column through each grip, the vertical run of pale face, the run
of the darker side band, and the run of skin, so we can say how much of the object's thickness is
still visible while the hand is on it.

    .venv/bin/python .scratch/3369-haul/look/measure_grip_budget.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path("/mnt/d/vibe/learn_draw/.scratch/3369-haul")
FACE = {(217, 211, 195), (206, 200, 185)}
BAND = {(180, 174, 158), (161, 154, 130), (158, 151, 130), (184, 176, 144)}
SKIN = {(154, 108, 82), (160, 117, 92), (108, 76, 57), (111, 78, 59), (140, 96, 72),
        (132, 93, 71), (168, 124, 96), (128, 88, 66), (146, 102, 76)}


def m(a, cols):
    out = np.zeros(a.shape[:2], bool)
    for c in cols:
        out |= (a[:, :, 0] == c[0]) & (a[:, :, 1] == c[1]) & (a[:, :, 2] == c[2])
    return out


def main():
    a = np.asarray(Image.open(HERE / "evidence/r9/artwork.png").convert("RGB")).astype(int)
    face, band, skin = m(a, FACE), m(a, BAND), m(a, SKIN)
    for tag, x0, x1 in (("A", 95, 130), ("B", 392, 435)):
        print(f"\n=== grip {tag} (x {x0}..{x1}) ===")
        print(" col |  face run | band run | skin run | visible thickness under/over hand")
        for x in range(x0, x1 + 1, 3):
            def rn(mask):
                idx = np.nonzero(mask[:, x])[0]
                return f"{idx.min()}-{idx.max()}" if len(idx) else "-"
            print(f" {x:3d} | {rn(face):>9} | {rn(band):>8} | {rn(skin):>8}")
    # how much of the out-line is drawn across a hand: is there any dark line over the skin?
    print("\nskin px total:", int(skin.sum()), " face:", int(face.sum()), " band:", int(band.sum()))


if __name__ == "__main__":
    main()
