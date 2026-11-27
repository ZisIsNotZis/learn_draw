#!/usr/bin/env python3
"""Measure the readers' triage numbers, so the three cold reads can be summed without trusting me.

    .venv/bin/python .scratch/3369-haul/triage.py [PNG]

Reads the shipped PNG (or the one named) and prints, in the order they are quoted in NOTES.md:

  A  a mask whose ground rule is "figures from the feet up"      — what the paper should have used
  B  a mask whose rule is "a fixed band of the wall"             — what the paper was checked against
  L  the load's pale fill and tan stripes, by colour, and the seam's own rendered value
  W  the pale shirt cuff's value and the number of pixels it covers

Every number here is a read of the PNG's own pixels; nothing is taken from the source.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PNG = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "evidence" / "r0" / "artwork.png"


def near(im, rgb, tol=3):
    return np.all(np.abs(im - np.array(rgb)) <= tol, axis=-1)


def grey(im):
    """Relative luminance, 0-255, sRGB weights."""
    return im.astype(float) @ np.array([0.2126, 0.7152, 0.0722])


def report(im):
    lum = grey(im)
    h, w = lum.shape

    # A — figure-ground, the way a picture is judged: the dark band the feet stand on, then up.
    foot_band = lum[int(h * 0.66):int(h * 0.70)].mean(axis=0)
    above = lum[int(h * 0.30):int(h * 0.685)]
    fig_a = (above < foot_band.mean() - 6).sum()
    ground_a = above.size - fig_a

    # B — the same question asked of one slice of wall, as the published paper's check did.
    wall = lum[int(h * 0.22):int(h * 0.28), int(w * 0.55):int(w * 0.95)]
    fig_b = (wall < wall.mean() - 6).sum()
    ground_b = wall.size - fig_b
    return dict(fig_a=fig_a, ground_a=ground_a, fig_b=fig_b, ground_b=ground_b,
                wall_mean=round(float(wall.mean()), 1), foot_mean=round(float(foot_band.mean()), 1))


def load(im):
    pale = near(im, (217, 211, 195)) | near(im, (206, 200, 185))
    ys, xs = np.nonzero(pale)
    tan = near(im, (189, 178, 148)) | near(im, (184, 176, 144))
    return dict(pale_px=int(pale.sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                tan_px=int(tan.sum()), seam_lum=float(grey(im)[299, 252]),
                face_lum=float(grey(im)[299, 262]))


def cuffs(im):
    # A's cuff is the coat lifted by 1.3 (117,125,132); B's by 1.28 (122,112,105)
    a = near(im, (117, 125, 132))
    b = near(im, (122, 112, 105))
    return dict(a_cuff_px=int(a.sum()), b_cuff_px=int(b.sum()),
                a_cuff_lum=round(float(grey(im)[252, 110]), 1),
                load_lum=round(float(grey(im)[300, 262]), 1))


def main():
    im = np.array(Image.open(PNG).convert("RGB"))
    print(PNG)
    print("A/B figure vs ground-rule:", report(im))
    print("L load:", load(im))
    print("W cuffs:", cuffs(im))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
