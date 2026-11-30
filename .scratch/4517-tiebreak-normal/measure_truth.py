"""How precise is the independent judge R, and are the disagreements slivers or areas?

`measure_fix2.py` produced the thing the assignment wanted -- 1 picture class, 1 SVG byte, across
10 key orders, on both scenes -- and simultaneously failed P3: the converged picture sits FURTHER
from the independent judge R (753 px vs shipped's 645). Two very different readings produce that:

  (a) the fix converged on something geometrically worse (a real regression), or
  (b) R's own rasterisation convention differs from the SVG pipeline by slivers, and the
      difference between 645 and 753 is inside that convention noise.

So measure R against itself: sample at 1x and at 4x (majority downsampled). The disagreement
between R@1x and R@4x is R's own uncertainty -- nothing below it can be resolved by this judge.
Then split the shipped-vs-R and fixed-vs-R differences into sliver pixels (adjacent to a
colour boundary) and area pixels (not adjacent).

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_truth.py
"""
import copy
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402
from measure_fix2 import svg_fixed  # noqa: E402


def downsample(colour, ss):
    h, w = colour.shape[0] // ss, colour.shape[1] // ss
    out = np.zeros((h, w, 3), dtype=np.uint8)
    blocks = colour[:h * ss, :w * ss].reshape(h, ss, w, ss, 3)
    for y in range(h):
        for x in range(w):
            vals, counts = np.unique(blocks[y, :, x, :, :].reshape(-1, 3), axis=0,
                                     return_counts=True)
            out[y, x] = vals[np.argmax(counts)]
    return out


def boundary(mask, radius=1):
    """True near a 0/1 boundary of `mask`."""
    out = np.zeros_like(mask)
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            out |= mask != np.roll(np.roll(mask, dy, axis=0), dx, axis=1)
    return out


def split(diff, colour_ref, bg):
    """(sliver px, area px): a sliver touches a colour change in the judge itself."""
    edges = boundary((colour_ref != bg).any(axis=2), 1)
    sliver = int((diff & edges).sum())
    return sliver, int(diff.sum()) - sliver


def main():
    print("Judge R's own resolution: R@1x vs R@4x (majority)")
    for label, path in (("shipped", N.SHIPPED), ("candidate", N.CANDIDATE)):
        spec = N.load(path)
        _w, _h, background, _f = N.assemble.scene(copy.deepcopy(spec))
        bg = np.array([int(background[i:i + 2], 16) for i in (1, 3, 5)], dtype=np.uint8)

        r1 = N.reference_picture(spec, ss=1)
        r4 = downsample(N.reference_picture(spec, ss=4), 4)
        self_diff = N.diff_px((r1 != bg).any(axis=2), (r4 != bg).any(axis=2))
        print(f"\n{'=' * 76}\n{label}\n{'=' * 76}")
        print(f"  R@1x vs R@4x silhouette difference: {self_diff} px   <- judge's own noise floor")

        shipped = N.picture_rgb(N.svg_shipped(spec))
        fixed = N.picture_rgb(svg_fixed(spec))
        for name, pic in (("shipped", shipped), ("fixed", fixed)):
            dm = (pic != bg).any(axis=2) ^ (r4 != bg).any(axis=2)
            sliver, area = split(dm, r4, bg)
            print(f"  {name:8s} vs R@4x: total {int(dm.sum()):5d} px = "
                  f"sliver {sliver:5d} + area {area:5d}")

        d_ship = N.diff_px((shipped != bg).any(axis=2), (r4 != bg).any(axis=2))
        d_fix = N.diff_px((fixed != bg).any(axis=2), (r4 != bg).any(axis=2))
        gap = d_fix - d_ship
        verdict = ("UNRESOLVABLE: the shipped-vs-fixed gap is inside the judge's own noise"
                   if abs(gap) <= self_diff else
                   "RESOLVED: the fix is genuinely farther from the reference")
        print(f"  gap fixed-shipped = {gap:+d} px vs judge noise {self_diff} px -> {verdict}")


if __name__ == "__main__":
    main()
    print(N.STEP_COMPLETE.format(name="measure_truth", code=0))
