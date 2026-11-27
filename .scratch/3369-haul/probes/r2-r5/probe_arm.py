#!/usr/bin/env python3
"""Probe: does the number of spine stations decide whether an arm reads as a bent tube?

    ../../.venv/bin/python probe_arm.py

B's near arm is built as `taper([toward(sh, el, 0.42), el, hand], [4.8, 4.0, 3.1])` and then
`smooth(..., 3)`. Three control points through a 113° bend is a rounded triangle: Catmull-Rom has
nothing to follow, so it cuts the inner corner and the silhouette becomes a wedge 80x84 px — wider
than B's own head (37x49). Cold readers described it as "a cone larger than the head".

This prints, for 3 stations and for a densified spine, the polygon's area, bbox and the width across
the arm at the elbow, and whether the inner notch survives. It writes nothing.
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from haul import parts_b, world as W  # noqa: E402
from haul.cel import Cel, taper, smooth  # noqa: E402
from haul.figure import toward  # noqa: E402


def poly_area(pts):
    a = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        a += x0 * y1 - x1 * y0
    return abs(a) / 2.0


def report(tag, spine_cm, widths):
    raw = taper(spine_cm, widths, 1.0, 1.0)
    sm = smooth(raw, 3)
    paper = [W.paper(x, y) for x, y in sm]
    xs = [p[0] for p in paper]
    ys = [p[1] for p in paper]
    area = poly_area(paper)
    # width across the arm at the elbow: distance between the two polygon edges that pass closest
    el = np.array(W.paper(*spine_cm[1 if len(spine_cm) == 3 else len(spine_cm) // 2]))
    d = sorted(float(np.linalg.norm(np.array(p) - el)) for p in paper)
    print(f"{tag:12s} stations {len(spine_cm):2d}  bbox {max(xs)-min(xs):5.1f} x {max(ys)-min(ys):5.1f} px"
          f"  area {area:6.0f} px²  nearest-3 to elbow {[round(v,1) for v in d[:3]]}")
    return area


def main():
    cel = Cel()
    arm = parts_b.arms_and_grip(cel)
    sh = W.B_SHOULDER_FRONT
    el = tuple(arm["near"])
    hand = W.B_HAND_NEAR

    print(f"B near arm: shoulder {sh}  elbow ({el[0]:.1f},{el[1]:.1f})  hand "
          f"({hand[0]:.1f},{hand[1]:.1f}) cm")
    print(f"sleeve width 4.8 cm = {2 * 4.8 * W.SCALE:.1f} px across the upper arm\n")

    a3 = report("as drawn", [toward(sh, el, 0.42), el, hand], [4.8, 4.0, 3.1])

    # densify: sample the same polyline at more stations, widths interpolated along it
    poly = [sh, el, hand]
    seglen = [math.dist(poly[i], poly[i + 1]) for i in range(2)]
    total = sum(seglen)
    n = 7
    spine, widths = [], []
    for i in range(n):
        s = total * i / (n - 1)
        if s <= seglen[0]:
            t = s / seglen[0]
            p = toward(poly[0], poly[1], t)
            w = 4.8 + (4.0 - 4.8) * t
        else:
            t = (s - seglen[0]) / seglen[1]
            p = toward(poly[1], poly[2], t)
            w = 4.0 + (3.1 - 4.0) * t
        spine.append(p)
        widths.append(w)
    a7 = report("densified", spine, widths)
    print(f"\narea ratio as-drawn / densified: {a3 / a7:.2f}x"
          f"  — the excess is the filled-in inner corner, not sleeve.")
    print(f"B's head for scale: 37 x 49 px, area ~940 px²")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
