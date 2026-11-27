"""Visible AREA per piece, in paper pixels, from the same depth engine the build uses.

WHY. `study/probe_parts_area.py` counts surviving FACES per part, and a face count cannot tell
"the fingers are drawn" from "a sliver of the fingers is drawn". This sums the shoelace area of every
visible path, which is what the reader actually gets.

The question it settles: `parts_grip.hand()` emits the mitt silhouette at `base + 0.40` and the three
finger capsules at `base + 0.36`, i.e. the fingers are BEHIND the palm's own fill. If so, the finger
area the reader sees is only the part beyond the mitt's outline, and no amount of moving the mitt
makes the fingers legible.

Usage: .venv/bin/python study/probe_part_area.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
sys.path.insert(0, str(SLICE))
sys.path.insert(0, str(SLICE / "vendor"))

import numpy as np  # noqa: E402

from haul import parts_a, parts_b, parts_load, parts_stair  # noqa: E402
from haul.cel import Cel  # noqa: E402
from vector_visibility import visible_regions  # noqa: E402


def path_area(d):
    """Shoelace area of an SVG path of the form 'M x,y L x,y ... Z' (what visible_regions emits)."""
    nums = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", d)]
    pts = np.array(nums).reshape(-1, 2)
    x, y = pts[:, 0], pts[:, 1]
    return abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))) / 2.0


def main():
    cel = Cel()
    parts_stair.ground(cel)
    parts_stair.wall(cel)
    parts_stair.flight(cel)
    parts_load.shadow(cel)
    parts_b.boots(cel)
    parts_b.legs(cel)
    parts_b.body(cel)
    parts_b.arms_and_grip(cel)
    parts_b.head(cel)
    parts_load.load(cel)
    parts_a.boots(cel)
    parts_a.legs(cel)
    parts_a.body(cel)
    parts_a.arms_and_grip(cel)
    parts_a.head(cel)

    area = {}
    for path, colour, part in visible_regions(cel.faces):
        area[part] = area.get(part, 0.0) + path_area(path)

    want = ("hand", "finger", "thumb", "nail", "knuckle", "grip", "arm")
    rows = sorted(((v, k) for k, v in area.items() if any(w in k for w in want)), reverse=True)
    print(f"{len(cel.faces)} faces; visible area in paper px^2, per piece:")
    for v, k in rows:
        print(f"  {k:26s} {v:8.1f}")
    print("\nfor reference: one grip is ~34 x 23 px, i.e. ~780 px^2 of hand in total.")
    print("a finger capsule of 3.3 x 2.5 cm is ~8.6 x 6.5 px = ~44 px^2 on paper.")


if __name__ == "__main__":
    main()
