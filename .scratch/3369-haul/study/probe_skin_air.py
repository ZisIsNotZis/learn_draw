"""How many SKIN pixels have wall/background directly beside them, with no load and no sleeve?

WHY. r7's two blind readers named this as their single weakest thing and both revisions since have
had to respect it: "a lobe hanging free in the air", "a claw poking the near edge". r8's fix
(TIP_BANDS 1.55 -> 1.02) was measured as 33 px at A and 58 px at B of skin over bare background
going to 0/0. Any later change to the hand's OUTLINE can bring it back silently, because a lobe that
reaches `across_tip` is only on the load when there is load under it -- and the load's side band
stops at u 0.875, while B grips at u 0.950.

So this counts, per grip, the skin pixels that have BACKGROUND within one pixel, background being
neither the load's own three tones, nor the sleeve's coat value, nor ink.

Usage: .venv/bin/python study/probe_skin_air.py [rev]     (default study/look/r11a)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SLICE = HERE.parent

SKIN = [(154, 108, 82), (160, 117, 92), (108, 76, 57), (111, 78, 59), (140, 96, 72),
        (132, 93, 71), (168, 124, 96), (128, 88, 66), (146, 102, 76), (120, 85, 67),
        (101, 75, 60), (154, 108, 82)]
LOAD = [(217, 211, 195), (206, 200, 185), (189, 178, 148), (180, 174, 158),
        (184, 176, 144), (161, 154, 130), (158, 151, 130)]
COAT = [(58, 70, 80), (51, 62, 71), (45, 54, 62), (71, 57, 47), (63, 51, 42), (95, 74, 60)]


def near(a, tones, tol=14):
    m = np.zeros(a.shape[:2], bool)
    for t in tones:
        d = np.abs(a.astype(int) - np.array(t)).max(axis=2)
        m |= d <= tol
    return m


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else "study/look/r11a"
    p = SLICE / rev / "artwork.png"
    a = np.asarray(Image.open(p).convert("RGB"))
    skin = near(a, SKIN, 10)
    ok = near(a, LOAD, 10) | near(a, COAT, 12) | skin

    def dilate(m):
        out = m.copy()
        out[1:, :] |= m[:-1, :]
        out[:-1, :] |= m[1:, :]
        out[:, 1:] |= m[:, :-1]
        out[:, :-1] |= m[:, 1:]
        return out

    air = dilate(~ok)
    ys, xs = np.nonzero(skin)
    print(f"image {p} ({p.stat().st_size} B); skin px {len(ys)}")
    for tag, m in (("A", xs < 300), ("B", xs >= 300)):
        if not m.any():
            print(f"  {tag}: no skin")
            continue
        s = np.zeros_like(skin)
        s[ys[m], xs[m]] = True
        exposed = int((s & air).max() if False else (s & dilate(~ok)).sum())
        bad = np.zeros_like(skin)
        bad[ys[m], xs[m]] = True
        # skin pixel with background among its 4-neighbours
        n = np.zeros_like(skin)
        n[1:, :] |= ~ok[:-1, :]
        n[:-1, :] |= ~ok[1:, :]
        n[:, 1:] |= ~ok[:, :-1]
        n[:, :-1] |= ~ok[:, 1:]
        exposed = int((bad & n).sum())
        print(f"  {tag}: skin bbox x {xs[m].min()}..{xs[m].max()} y {ys[m].min()}..{ys[m].max()}"
              f"  |  skin px touching background: {exposed}")


if __name__ == "__main__":
    main()
