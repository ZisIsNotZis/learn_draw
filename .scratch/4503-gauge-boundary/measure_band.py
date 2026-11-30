"""The ambiguous region has an AREA. Measure it.

The renderer's clip is exact where |depth_a - depth_b| > EPS and ambiguous where it is not.
So a pair can change a pixel only if the region

    {p in overlap : |depth_a(p) - depth_b(p)| <= EPS}

has positive rasterised area. Because the depth difference is linear over screen space, that
region is the overlap clipped between two parallel lines, and its area is exact -- no sampling.

This script counts, per scene, the pairs whose ambiguous region reaches half a pixel and a whole
pixel, and compares that against `classes == 1`. It also separates the pairs the page's 1 px
overlap floor already keeps (bands live inside an overlap, so a pair with no overlap has none).

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_band.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import vector_visibility as vv  # noqa: E402
import gauge  # noqa: E402
import measure_criterion as MC  # noqa: E402

EPS = 1e-7
TOL = MC.TOL


def _clip_halfplane(poly, f, keep_below):
    """Sutherland-Hodgman against f(p) <= 0 (keep_below) or f(p) >= 0."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp = f(p) if keep_below else -f(p)
        fq = f(q) if keep_below else -f(q)
        if fp <= 0:
            out.append(p)
        if (fp <= 0) != (fq <= 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out if len(out) >= 3 else []


def band_area(tri_a, plane_a, tri_b, plane_b, eps=EPS):
    """Exact area (px2) of {|depth_a - depth_b| <= eps} inside the projected overlap."""
    poly = gauge.overlap_poly(tri_a, tri_b)
    if len(poly) < 3:
        return 0.0

    def diff(p):
        return (plane_a[0] - plane_b[0]) * p[0] + (plane_a[1] - plane_b[1]) * p[1] \
            + (plane_a[2] - plane_b[2])

    up = _clip_halfplane(poly, lambda p: diff(p) - eps, True)
    if len(up) < 3:
        return 0.0
    down = _clip_halfplane(up, lambda p: diff(p) + eps, False)
    if len(down) < 3:
        return 0.0
    return gauge._poly_area(down)


def pairs(spec):
    prep = []
    for tri, fill, tag in gauge.faces(spec):
        plane = vv.depth_plane(tri)
        if plane is not None:
            prep.append((tri, fill, tag, plane, vv.bbox(tri)))
    out = []
    for i, (tri_a, fa, ta, pa, ba) in enumerate(prep):
        for tri_b, fb, tb, pb, bb in prep[i + 1:]:
            if not vv.overlaps(ba, bb) or not vv._positive_area_overlap(tri_a, tri_b):
                continue
            out.append((ta, fa, tb, fb, band_area(tri_a, pa, tri_b, pb)))
    return out


def main():
    floors = (0.5, 1.0)
    print("=" * 92)
    print("pairs whose ambiguous region {|d| <= EPS} reaches a given area, per scene")
    print("=" * 92)
    head = (f"  {'scene':28s} {'classes':>7s} {'pairs>0':>8s} {'>=0.5 px2':>10s} "
            f"{'>=1 px2':>9s} {'max band px2':>13s}")
    print(head)
    print("  " + "-" * (len(head) - 2))
    rows = []
    for label, spec in MC.SCENES:
        n = MC.classes(spec)
        ps = pairs(spec)
        pos = [p for p in ps if p[4] > 0]
        c05 = sum(1 for p in pos if p[4] >= floors[0])
        c1 = sum(1 for p in pos if p[4] >= floors[1])
        mx = max((p[4] for p in pos), default=0.0)
        rows.append((label, n, len(pos), c05, c1, ps))
        print(f"  {label:28s} {n:7d} {len(pos):8d} {c05:10d} {c1:9d} {mx:13.4g}")

    print()
    print("=" * 92)
    print("the band-area gate: green <=> no pair reaches the floor")
    print("=" * 92)
    for idx, floor in ((3, 0.5), (4, 1.0)):
        green = [lab for lab, _n, _p, a, b, _ps in rows
                 if (a if idx == 3 else b) == 0]
        agree = sum(1 for _lab, n, _p, a, b, _ps in rows
                    if (n == 1) == ((a if idx == 3 else b) == 0))
        fp = [lab for lab, n, _p, a, b, _ps in rows
              if (a if idx == 3 else b) == 0 and n != 1]
        fn = [lab for lab, n, _p, a, b, _ps in rows
              if (a if idx == 3 else b) > 0 and n == 1]
        print(f"\nfloor {floor} px2")
        print(f"  green on {len(green)}/{len(rows)} scenes"
              + (f": {green}" if 0 < len(green) <= 8 else ""))
        print(f"  agrees with (classes == 1): {agree}/{len(rows)}")
        print(f"  green but picture flips (false positive): {len(fp)} {fp[:5]}")
        print(f"  stable but gate red    (false negative): {len(fn)} {fn[:5]}")

    print()
    print("=" * 92)
    print("widest ambiguous regions in the shipped scene and in the two-box controls")
    print("=" * 92)
    for label, spec in MC.SCENES:
        if label not in ("shipped nut x+0", "candidate nut x+0", "twobox g=0 tilt=0",
                         "twobox g=0 tilt=20", "isolated t=1e-06"):
            continue
        ps = sorted(pairs(spec), key=lambda p: -p[4])[:4]
        print(f"\n{label} (classes {MC.classes(spec)}):")
        for ta, fa, tb, fb, area in ps:
            print(f"  {ta:>12s} {fa} | {tb:<12s} {fb} band {area:.4g} px2")

    print("\n@@STEP-COMPLETE@@ measure_band exit=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
