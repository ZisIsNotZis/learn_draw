"""Which EDGE does a reader see at each grip?

Written after the owner reported that `probes/enclosure_test.py` moved the wrong way (r9: A 14 / B 6
-> r10: A 13 / B 14) while the picture got better, and asked to judge the grip by *which edge is
visible*, especially at the right hand.

WHY enclosure_test TEST 3 CANNOT ANSWER IT. TEST 3 takes, per row, the leftmost and rightmost skin
pixel and asks whether pale face exists to the left of the first and to the right of the last. The
slab runs along the row, so pale sits on BOTH sides of any hand anywhere along it -- mid-span, at an
end, gripping, or merely resting in front of it. TEST 3 therefore counts "rows in which the load
extends past the hand", which is not the question, and its value can move with the hand's x-extent
while the reading is unchanged. That is exactly the direction it moved between r9 and r10.

THE QUESTION, stated so a measurement can answer it. A reader judges a grip by the slab's own LOWER
EDGE (the ink stroke where the pale face meets the darker side band). Three states are distinguishable
in pixels, and only one of them reads as holding:

  EDGE VISIBLE ACROSS THE HAND  the stroke and the band keep running where the hand is: the hand is
                                BEHIND the edge = laid on the face or in front of the slab. This is
                                the r5-r9 defect, and it is what "rests on its face" looks like.
  EDGE CUT BY THE HAND          the stroke stops where the hand is and the hand's own ink takes over,
                                with skin on both sides of where the edge would run: the hand is IN
                                FRONT of the edge = hooked over it. This reads as holding.
  NO EDGE AT ALL                the hand covers the band completely, so no edge is legible at the
                                grip and the hand reads as a patch laid on the load.

METHOD. The edge's position is NOT guessed: it is the drawing's own datum, `world.contour(u, +1)`
sampled and mapped to paper, so this probe and the build cannot disagree about where the edge is. For
every column across a grip we compare that datum against the pixel classes, then count the columns in
each of the three states. Both directions are reported, because a hand that crosses the edge must show
skin on the FACE side of it and on the outside, which is perpendicular to the edge, not along a row.

Usage:  .venv/bin/python study/probe_edge_seen.py [rev]      rev default "study/look/r10f",
        relative to the slice root ("evidence/r9" and "study/look/r10f" both work).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent
sys.path.insert(0, str(SLICE))
from haul import world as W  # noqa: E402

FACE = {(217, 211, 195), (206, 200, 185)}
BAND = {(180, 174, 158), (189, 178, 148), (184, 176, 144), (161, 154, 130), (158, 151, 130)}
SKIN = {(154, 108, 82), (160, 117, 92), (108, 76, 57), (111, 78, 59), (140, 96, 72),
        (132, 93, 71), (168, 124, 96), (128, 88, 66), (146, 102, 76), (120, 85, 67),
        (101, 75, 60)}


def cls(px):
    """F face, B band/underside, S skin, I ink/outline, c other (cloth, wall, ground)."""
    t = (int(px[0]), int(px[1]), int(px[2]))
    if t in FACE:
        return "F"
    if t in BAND:
        return "B"
    if t in SKIN:
        return "S"
    if sum(t) < 210:
        return "I"
    return "c"


def edge_polyline(n=400):
    """The slab's drawn lower edge as paper points, sampled densely along u."""
    return [W.paper(*W.contour(i / n, +1)) for i in range(n + 1)]


def edge_y_by_x(poly, x0, x1):
    """Expected edge y at each integer column, interpolated along the polyline (the edge runs
    down-right and x is monotone along it, so x can index it)."""
    out = {}
    for (xa, ya), (xb, yb) in zip(poly, poly[1:]):
        if xb == xa:
            continue
        lo, hi = (xa, xb) if xa < xb else (xb, xa)
        for x in range(max(int(np.ceil(lo)), x0), min(int(np.floor(hi)), x1) + 1):
            t = (x - xa) / (xb - xa)
            out[x] = ya + t * (yb - ya)
    return out


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else "study/look/r10f"
def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else "evidence/r11"
    p = SLICE / rev / "artwork.png"
    a = np.asarray(Image.open(p).convert("RGB"))
    print(f"image {p} ({p.stat().st_size} B)")

    poly = edge_polyline()
    for tag, u in (("A", W.GRIP_U["a"]), ("B", W.GRIP_U["b"])):
        hx, hy = W.paper(*W.contour(u, +1))
        x0, x1 = int(hx) - 24, int(hx) + 24
        ey = edge_y_by_x(poly, x0, x1)
        ylo = int(min(ey.values())) - 26
        yhi = int(max(ey.values())) + 22
        print(f"\n=== grip {tag}: contour(+1) at paper x={hx:.1f} y={hy:.1f} (u={u});"
              f" window x {x0}..{x1} y {ylo}..{yhi}")
        print("    '|' the drawn edge datum; 's' = skin exactly on it")
        print("      " + "".join(str(x % 10) for x in range(x0, x1 + 1)))
        for y in range(ylo, yhi + 1):
            row = []
            for x in range(x0, x1 + 1):
                ch = cls(a[y, x])
                if x in ey and abs(ey[x] - y) < 0.6:
                    ch = "|" if ch != "S" else "s"
                row.append(ch)
            print(f"y{y:4d} " + "".join(row))

        states = {"edge visible (F/B/I at datum)": 0, "edge cut by skin": 0,
                  "hand covers band (no edge)": 0}
        skin_face_side = skin_outside = 0
        hand_cols = []
        for x in range(x0, x1 + 1):
            if x not in ey:
                continue
            ye = int(round(ey[x]))
            lo = max(0, ye - 14)
            col = [cls(a[y, x]) for y in range(lo, min(a.shape[0], ye + 13))]
            mid = ye - lo
            if "S" not in col:
                continue
            hand_cols.append(x)
            if any(c == "S" for c in col[:mid]):
                skin_face_side += 1
            if any(c == "S" for c in col[mid + 1:]):
                skin_outside += 1
            at = col[mid]
            if at == "S" or col[mid - 1] == "S" or col[mid + 1] == "S":
                # R24 (r11): this used to ask whether BAND colour sat ABOVE the datum
                # (`col[:mid]`), which is the FACE side. The band is by definition BELOW the
                # datum, so that test could never be true and every skin-at-the-edge column fell
                # into "hand covers band". The decisive state of this criterion -- skin
                # interrupting the edge stroke while the band still runs outside it, i.e. the hand
                # in FRONT of the edge, hooked over it -- was therefore unreachable. Found by
                # reading the classifier against its own docstring, not by looking at a picture.
                # The band is now looked for OUTSIDE the datum.
                if "B" in col[mid + 1:]:
                    states["edge cut by skin"] += 1
                else:
                    states["hand covers band (no edge)"] += 1
            else:
                states["edge visible (F/B/I at datum)"] += 1

        n = len(hand_cols)
        print(f"    hand columns {n}" +
              (f" (x {min(hand_cols)}..{max(hand_cols)})" if n else ""))
        for k, v in states.items():
            pct = f"  ({100.0 * v / n:.0f}%)" if n else ""
            print(f"      {k:32s} {v:3d}{pct}")
        if n:
            print(f"      skin ABOVE datum (face side, must be >0 to straddle):"
                  f" {skin_face_side:3d}  ({100.0 * skin_face_side / n:.0f}%)")
            print(f"      skin BELOW datum (outside)                         :"
                  f" {skin_outside:3d}  ({100.0 * skin_outside / n:.0f}%)")


if __name__ == "__main__":
    main()
