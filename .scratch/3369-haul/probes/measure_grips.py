"""Measure the grips in any render of this picture: is the skin on the load, or in the air?

    .venv/bin/python .scratch/3369-haul/probes/measure_grips.py OUTDIR [PREFIX]

OUTDIR must contain artwork.png - an --out directory from build-haul.py is the intended input.
It writes OUTDIR/grip-measure.json, so pointing it at evidence/rN leaves an extra file inside the
shipped revision; copy the PNG elsewhere if you want to keep the tree clean.

Reads OUTDIR/artwork.png and the slice's own world module, and reports for each hand how many skin
pixels lie on the load's pale face, on its side band, and past the band over bare background. The
last number is the one both cold readers of r7 named as the frame's weakest thing ("a lobe hanging
free in the air"): a hand that holds the load cannot have skin with nothing under it.

The measurement is in the slab's own frame, not in paper rows, because the load is tilted 19.7 deg
and the side band is 11 px: a vertical count at a tilted edge overstates the band by ~7% and would
have passed r7. Stations are found by nearest point on the drawn spine, so this works for any
revision without retuning.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "vendor"))
from haul import world as W  # noqa: E402

SKIN = [(154, 108, 82), (160, 117, 92), (132, 93, 71), (108, 76, 57), (111, 78, 59), (140, 100, 76)]


def main():
    if len(sys.argv) < 2:
        print("usage: measure_grips.py OUTDIR [PREFIX]  (OUTDIR must contain artwork.png;\n"
              "it writes OUTDIR/grip-measure.json, so do not point it at evidence/rN)")
        sys.exit(2)
    out = Path(sys.argv[1])
    png = out / "artwork.png"
    if len(sys.argv) > 2:
        png = out / f"{sys.argv[2]}.png"
    a = np.asarray(Image.open(png).convert("RGB")).astype(int)
    H, Wd = a.shape[:2]
    skin = np.zeros((H, Wd), bool)
    for c in SKIN:
        skin |= (np.abs(a - np.array(c)).max(axis=2) <= 6)

    ST = [(i / 300.0, W.slab_spine(i / 300.0)) for i in range(301)]
    band = W.SIDE_PX / W.SCALE

    def past_edge(px, py):
        pcm = ((px - W.ORIGIN[0]) / W.SCALE, (W.ORIGIN[1] - py) / W.SCALE)
        _, u, c = min(((math.dist(c, pcm), u, c) for u, c in ST), key=lambda t: t[0])
        n = W.contour(u, +1)
        wx, wy = n[0] - c[0], n[1] - c[1]
        ln = math.hypot(wx, wy) or 1.0
        v = (pcm[0] - c[0], pcm[1] - c[1])
        return (v[0] * wx + v[1] * wy) / ln - W.half_width(u)

    ys, xs = np.nonzero(skin)
    res = {"png": str(png), "side_band_cm": round(band, 3), "hands": {}}
    print(f"{png}\n  side band {band:.2f} cm = {W.SIDE_PX:.1f} px")
    for tag, x0, x1, y0 in (("a", 0, 300, 200), ("b", 300, Wd, 330)):
        sel = (xs >= x0) & (xs < x1) & (ys > y0)
        past = np.array([past_edge(x, y) for y, x in zip(ys[sel], xs[sel])])
        if not len(past):
            print(f"  {tag}: no skin pixels")
            continue
        face = int((past < 0).sum())
        onb = int(((past >= 0) & (past <= band)).sum())
        air = int((past > band).sum())
        res["hands"][tag] = dict(n=int(len(past)), on_face=face, on_band=onb, over_air=air,
                                 pct_air=round(100 * air / len(past), 1),
                                 past_edge_cm=[round(float(past.min()), 2),
                                               round(float(past.max()), 2)])
        print(f"  {tag}: {len(past)} skin px | face {face} | band {onb} | "
              f"AIR {air} ({100*air/len(past):.0f}%) | past-edge {past.min():+.2f}..{past.max():+.2f} cm")
    (out / "grip-measure.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf8")
    print(f"  wrote {out/'grip-measure.json'}")


if __name__ == "__main__":
    main()
