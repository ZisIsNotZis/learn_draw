#!/usr/bin/env python3
"""Probe: measure B's near arm in the render, as a silhouette, not from the source.

    ../../.venv/bin/python look_arm_mask.py [r2]

Two readers of r1 said "a cone larger than the head". Whether that is still true is a pixel
question. This prints, for the pinned box around B's arm:
  - the coat-coloured mask's bbox, area, and the area of the largest inscribed square-free shape
  - B's head bbox for scale
  - the width across the arm sampled every 8 px down its own length, which is what tells a tube from
    a triangle
Writes nothing.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
COAT_B = (0x47, 0x39, 0x2f)
COAT_B_FAR = (0x3f, 0x33, 0x2a)
SKIN = (0x9a, 0x6c, 0x52)


def near(im, rgb, tol=3):
    return np.all(np.abs(im.astype(int) - np.array(rgb)) <= tol, axis=-1)


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else "r2"
    im = np.array(Image.open(HERE / "evidence" / tag / "artwork.png").convert("RGB"))

    coat = near(im, COAT_B) | near(im, COAT_B_FAR)
    # B's arm lives right of x=300 and above the belt; the jacket is inside x 305..375
    box = (slice(300, 400), slice(305, 400))
    m = np.zeros_like(coat)
    m[box] = coat[box]
    ys, xs = np.nonzero(m)
    print(f"{tag} B coat mask in x305..400,y300..400: {m.sum()} px  "
          f"bbox x {xs.min()}..{xs.max()} y {ys.min()}..{ys.max()}")

    skin = near(im, SKIN)
    ys2, xs2 = np.nonzero(skin)
    # B's hand is the skin blob nearest his end of the slab (x ~ 380)
    sel = (xs2 > 350)
    print(f"    B hand skin bbox x {xs2[sel].min()}..{xs2[sel].max()} "
          f"y {ys2[sel].min()}..{ys2[sel].max()}  ({int(sel.sum())} px)")

    print("\n    rows: y, coat-run x-span, run width  (a tube keeps a readable width; a triangle "
          "grows monotonically toward the shoulder)")
    for y in range(300, 400, 8):
        row = np.nonzero(m[y])[0]
        if len(row):
            print(f"    y={y:3d}  x {row.min():3d}..{row.max():3d}  span {row.max()-row.min()+1:3d}"
                  f"  filled {len(row):3d}")
        else:
            print(f"    y={y:3d}  -")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
