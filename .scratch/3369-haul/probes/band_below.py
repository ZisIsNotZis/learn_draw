"""Side-band colour visible BELOW each hand: the load continuing past the hand.

Why this is a separate question from `edge_seen.py`: `edge_seen` asks what happened to the drawn edge
*at* the edge's station, column by column. This asks the weaker, earlier question -- after the hand,
does the load's darker near-side band still show along the same columns? If the band survives under the
hand, the hand sits on a surface that continues; if it does not, the hand and the load's end are one
silhouette.

    .venv/bin/python .scratch/3369-haul/probes/band_below.py evidence/r13

Windows are fixed per grip (the same the edge probe uses) and the count is over the columns where skin
appears at all, so a hand that widens adds columns instead of changing the ratio by accident.

R25 NOTE: the numbers this probe gives for r9/r11/r12 differ by one column from the table that was
published in REBUILD.md before r13 (14/25 at B where this says 14/26). The old table was produced by a
throw-away script whose window is not in the repository; rather than quote a number with no probe behind
it, REBUILD.md now publishes this probe's output for every revision, and says so.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent

# The slab's own palette. BAND is the near-side band: the darker strip below the lit face.
FACE = {(217, 211, 195), (206, 200, 185)}
BAND = {(180, 174, 158), (161, 154, 130), (158, 151, 130), (184, 176, 144)}
SKIN = {(154, 108, 82), (160, 117, 92), (108, 76, 57), (111, 78, 59), (140, 96, 72),
        (132, 93, 71), (168, 124, 96), (128, 88, 66), (146, 102, 76)}
WINDOWS = (("A", 95, 133), ("B", 382, 435))


def mask(a, colours):
    out = np.zeros(a.shape[:2], bool)
    for c in colours:
        out |= (a[:, :, 0] == c[0]) & (a[:, :, 1] == c[1]) & (a[:, :, 2] == c[2])
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    rev = sys.argv[1]
    p = (HERE / rev / "artwork.png") if (HERE / rev / "artwork.png").exists() else HERE / rev
    a = np.asarray(Image.open(p).convert("RGB")).astype(int)
    face, band, skin = mask(a, FACE), mask(a, BAND), mask(a, SKIN)
    print(f"{p}")
    for tag, x0, x1 in WINDOWS:
        cols = [x for x in range(x0, x1 + 1) if skin[:, x].any()]
        below = sum(1 for x in cols
                    if band[:, x].any() and (np.nonzero(band[:, x])[0] > np.nonzero(skin[:, x])[0].min()).any())
        face_below = sum(1 for x in cols
                         if face[:, x].any() and (np.nonzero(face[:, x])[0] > np.nonzero(skin[:, x])[0].min()).any())
        pct = (100 * below // len(cols)) if cols else 0
        print(f"  grip {tag}: hand columns {len(cols):2d}  band colour below the hand {below:2d} ({pct}%)"
              f"  face below it {face_below:2d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
