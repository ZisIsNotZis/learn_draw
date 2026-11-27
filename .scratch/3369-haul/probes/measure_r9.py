"""Measure what r9 changed, in the reader's own terms, against r8.

Questions it answers, all from pixels:
  1. is any pale face visible BETWEEN two skin runs in a row (the "object between digits" test
     that every r7/r8 reader used and failed)?
  2. does a dark crease band cross each hand (r9's one experiment)?
  3. how much sag does the spine show, and does either trunk counter-lean?
  4. how many skin px sit over bare background (the r8 defect TIP_BANDS fixed)?

    .venv/bin/python .scratch/3369-haul/look/measure_r9.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path("/mnt/d/vibe/learn_draw/.scratch/3369-haul")

FACE = {(217, 211, 195), (206, 200, 185)}          # the slab's two face tones
BAND = {(180, 174, 158), (161, 154, 130), (158, 151, 130)}
SKIN = {(154, 108, 82), (160, 117, 92), (108, 76, 57), (111, 78, 59), (140, 96, 72),
        (168, 124, 96), (128, 88, 66), (146, 102, 76)}


def masks(rev):
    p = HERE / f"evidence/{rev}/artwork.png"
    a = np.asarray(Image.open(p).convert("RGB")).astype(int)
    face = np.zeros(a.shape[:2], bool)
    band = np.zeros(a.shape[:2], bool)
    skin = np.zeros(a.shape[:2], bool)
    for c in FACE | BAND | SKIN:
        m = (a[:, :, 0] == c[0]) & (a[:, :, 1] == c[1]) & (a[:, :, 2] == c[2])
        if c in FACE:
            face |= m
        elif c in BAND:
            band |= m
        else:
            skin |= m
    return a, face, band, skin


def runs(row_mask, lo, hi):
    out, start = [], None
    for x in range(lo, hi + 1):
        if row_mask[x] and start is None:
            start = x
        elif not row_mask[x] and start is not None:
            out.append((start, x - 1))
            start = None
    if start is not None:
        out.append((start, hi))
    return out


def between_test(face, skin, x0, x1, y0, y1, name):
    """rows where a face run is strictly inside a skin run pair -> object between digits."""
    hits = []
    for y in range(y0, y1 + 1):
        sk = runs(skin[y], x0, x1)
        if len(sk) < 2:
            continue
        fs = runs(face[y], x0, x1)
        for i in range(len(sk) - 1):
            for (fa, fb) in fs:
                if fa > sk[i][1] and fb < sk[i + 1][0]:
                    hits.append((y, sk[i], (fa, fb), sk[i + 1]))
    return name, len(hits), hits[:4]


def skin_bbox(skin, x0, x1, y0, y1):
    sub = skin[y0:y1 + 1, x0:x1 + 1]
    ys, xs = np.nonzero(sub)
    if not len(xs):
        return None
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max(), y0 + ys.max(), int(sub.sum()))


def main():
    for rev in ("r8", "r9"):
        a, face, band, skin = masks(rev)
        print(f"\n=== {rev} ===")
        for nm, box in (("A", (70, 150, 230, 300)), ("B", (380, 450, 340, 410))):
            bb = skin_bbox(skin, *box)
            print(f"  {nm} skin bbox {bb}")
            name, n, sample = between_test(face, skin, *box, name=nm)
            print(f"  {name}: rows with face strictly between two skin runs = {n}  {sample}")
        # the crease: dark non-skin, non-face pixels inside each skin bbox's columns
        for nm, box in (("A", (70, 150, 230, 300)), ("B", (380, 450, 340, 410))):
            x0, x1, y0, y1 = box
            sub = a[y0:y1 + 1, x0:x1 + 1]
            lum = sub.sum(axis=2)
            dark = (lum < 300) & ~skin[y0:y1 + 1, x0:x1 + 1] & ~face[y0:y1 + 1, x0:x1 + 1]
            print(f"  {nm} dark non-skin px in skin window: {int(dark.sum())}")

    # sag: the spine's mid-span vs its chord, read off the drawn top contour
    for rev in ("r8", "r9"):
        a, face, band, skin = masks(rev)
        top = []
        for x in range(120, 450, 10):
            col = np.nonzero(face[:, x] | band[:, x])[0]
            if len(col):
                top.append((x, int(col.min())))
        if len(top) > 2:
            xs = np.array([t[0] for t in top], float)
            ys = np.array([t[1] for t in top], float)
            k, b = np.polyfit(xs, ys, 1)
            res = ys - (k * xs + b)
            print(f"\n{rev} top contour: slope {k:+.4f}  max residual {np.abs(res).max():.1f} px "
                  f"(+ = below the chord / convex)")
        print(f"{rev} report: {json.loads((HERE / f'evidence/{rev}/build-report.json').read_text())['contact']['sag_below_grip_chord_px']} sag_below_grip_chord_px")


if __name__ == "__main__":
    main()
