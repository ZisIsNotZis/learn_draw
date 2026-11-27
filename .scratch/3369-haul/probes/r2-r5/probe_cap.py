#!/usr/bin/env python3
"""Probe: do the load's end caps follow their own radius?

    ../../.venv/bin/python probe_cap.py

`cel.taper()` builds each end cap as `centre + n̂·w·cos a + t̂·w·cap·sin a` for a in {22.5°, 45°,
67.5°, 90°}. If n̂ and t̂ are perpendicular unit vectors and cap == 1, every cap point sits exactly
`w` from the end of the spine, i.e. the silhouette closes on a circle of radius w. This script
measures that distance for the real spine and prints the worst overshoot in centimetres and pixels.

It also prints what the same measurement gave BEFORE the alias fix, so the number in NOTES.md can be
rechecked rather than taken on trust. Nothing here is written to the picture.
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from haul import parts_load, world as W  # noqa: E402
from haul.cel import taper  # noqa: E402

# measured on the pre-fix source (out = left aliased the side list into the output list, so every
# appended cap point moved left[-1] and the next one grew from it). Kept as the regression baseline.
BEFORE_PX = [0.0, 5.5, 10.1, 0.0]


def main():
    line, half = parts_load.spine()
    n = len(line)
    pts = [np.asarray(p, dtype=float) for p in taper(line, [half] * n, 1.0, 1.0)]
    end = np.asarray(line[-1], dtype=float)

    raw = np.asarray(line[-1], dtype=float) - np.asarray(line[-2], dtype=float)
    t = raw / (np.linalg.norm(raw) or 1.0)
    a_pt = np.asarray(line[max(n - 2, 0)], dtype=float)
    b_pt = np.asarray(line[min(n, n - 1)], dtype=float)
    tc = b_pt - a_pt
    tc = tc / (np.linalg.norm(tc) or 1.0)
    nrm = np.array([-tc[1], tc[0]])

    print(f"stations {n}  half-width {half:.3f} cm ({half * W.SCALE:.1f} px)  cap_end 1.0")
    print(f"t_end {t}  side normal {nrm}  n̂·t̂ = {float(nrm @ t):+.4f}")

    print("\nend-cap stations, radius from the spine's last point:")
    print("  #   angle   point (cm)            |p-c| cm   |p-c| px   error px   was")
    got = []
    for i, k in enumerate((1, 2, 3)):
        ang = math.pi / 2 * k / 4
        p = pts[n + i]
        r = float(np.linalg.norm(p - end))
        err = (r - half) * W.SCALE
        got.append(err)
        print(f"  {k}  {math.degrees(ang):5.1f}°  ({p[0]:7.2f},{p[1]:7.2f})   {r:7.3f}   "
              f"{r * W.SCALE:7.1f}   {err:+7.1f}   {BEFORE_PX[i]:+5.1f}")
    apex = end + t * half
    print(f"  apex   90.0°  ({apex[0]:7.2f},{apex[1]:7.2f})   {half:7.3f}   "
          f"{half * W.SCALE:7.1f}   {0.0:+7.1f}   {BEFORE_PX[3]:+5.1f}")

    worst = max(got)
    print(f"\nworst overshoot beyond the circle now: {worst:+.2f} px (was {max(BEFORE_PX):+.1f} px)")
    print("A cap that overshoots is not round: the outline grows a tip at the end.")
    return 0 if worst < 0.05 else 1


if __name__ == "__main__":
    raise SystemExit(main())
