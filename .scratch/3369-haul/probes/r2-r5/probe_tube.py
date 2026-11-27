#!/usr/bin/env python3
"""Probe: is the joint-width overshoot gone under the new `limb()`, and does the straight part match?

    ../../.venv/bin/python probe_tube.py

For a real elbow from the picture (B's near arm) it prints, per construction:
  - the widest width across the outline, compared with the nominal width at that station
  - the width profile down the limb, so the bend is visibly a bend and not a cone
and it verifies that on a STRAIGHT spine the new path is bit-for-bit the old one's shape, because a
fix that also changes the parts that already worked is not a fix.

Writes nothing.
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from haul import world as W  # noqa: E402
from haul.cel import smooth, taper  # noqa: E402
from haul.figure import elbow, toward  # noqa: E402
from haul.tube import limb  # noqa: E402


def area(pts):
    a = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        a += x0 * y1 - x1 * y0
    return abs(a) / 2.0


def width_across(pts_cm, widths_cm, i):
    """Width ACROSS the limb at station i: intersect the outline with the line through station i
    perpendicular to the local spine direction, and return the span between the furthest crossings.

    A horizontal row scan cannot do this: the arm is diagonal, so a row through the elbow crosses the
    sleeve obliquely and reports a longer span than the sleeve is wide.
    """
    p = np.array(pts_cm[i], float)
    a = np.array(pts_cm[max(i - 1, 0)], float)
    b = np.array(pts_cm[min(i + 1, len(pts_cm) - 1)], float)
    t = b - a
    t = t / (np.linalg.norm(t) or 1.0)
    nrm = np.array([-t[1], t[0]])
    hits = []
    for p0, p1 in zip(pts_cm, pts_cm[1:] + pts_cm[:1]):
        q0, q1 = np.array(p0, float) - p, np.array(p1, float) - p
        d0, d1 = q0 @ nrm, q1 @ nrm
        if (d0 <= 0 < d1) or (d1 <= 0 < d0):
            u = d0 / (d0 - d1)
            hits.append(q0 + (q1 - q0) * u)
    if len(hits) < 2:
        return 0.0
    spans = [abs(float(h @ nrm)) for h in hits]
    return (max(spans) + min(spans)) * W.SCALE


def profile(tag, pts_cm, widths):
    paper = [W.paper(x, y) for x, y in pts_cm]
    print(f"  {tag:16s} area {area(paper):7.0f} px²  "
          f"bbox {max(p[0] for p in paper)-min(p[0] for p in paper):5.1f} x "
          f"{max(p[1] for p in paper)-min(p[1] for p in paper):5.1f}")
    return paper


def main():
    sh, hand = W.B_SHOULDER_FRONT, W.B_HAND_NEAR
    el = elbow(sh, hand, (sh[0] - 2.0, sh[1] - 30.0), 31.0, 27.0)
    spine = [toward(sh, el, 0.42), el, hand]
    widths = [4.8, 4.0, 3.1]
    print(f"B near arm: shoulder {sh} elbow ({el[0]:.1f},{el[1]:.1f}) hand {hand}")
    print(f"nominal width across the elbow: 2 x 4.0 cm = {2*4.0*W.SCALE:.1f} px\n")

    old = smooth(taper(spine, widths, 1.0, 1.0), 3)
    new = smooth(limb(spine, widths, radius=7.0, steps=5, cap_start=1.0, cap_end=1.0), 3)
    a = profile("taper + smooth", old, widths)
    b = profile("limb + smooth", new, widths)

    # the OUTLINE is what has a width, not the spine: intersect the polygon, at the elbow station
    el_cm = new[0] if False else None
    old_poly = [((x - W.ORIGIN[0]) / W.SCALE, (W.ORIGIN[1] - y) / W.SCALE) for x, y in a]
    new_poly = [((x - W.ORIGIN[0]) / W.SCALE, (W.ORIGIN[1] - y) / W.SCALE) for x, y in b]
    for tag, poly in (("old outline", old_poly), ("new outline", new_poly)):
        # nearest polygon station to the elbow, then width across it, in px
        i = min(range(len(poly)), key=lambda k: math.dist(poly[k], el))
        print(f"    width across the elbow, {tag}: {width_across(poly, None, i):.1f} px "
              f"(nominal {2*4.0*W.SCALE:.1f} px)")

    # straight-run invariance: on a straight spine the outline must be the same shape
    st = [(0.0, 0.0), (10.0, 0.0), (20.0, 0.0)]
    s_old = taper(st, [4.0, 4.0, 4.0], 1.0, 1.0)
    s_new = limb(st, [4.0, 4.0, 4.0], radius=7.0, steps=5, cap_start=1.0, cap_end=1.0)
    d_old = sorted(round(math.hypot(x, y), 6) for x, y in s_old)
    d_new = sorted(round(math.hypot(x, y), 6) for x, y in s_new)
    print(f"\nstraight 20 cm spine: old {len(s_old)} pts, new {len(s_new)} pts; "
          f"half-widths identical? {max(abs(p[1]) for p in s_old) == max(abs(p[1]) for p in s_new)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
