"""Which pairs are the below-tolerance ones, really? Dump them instead of counting.

For boxes 5 model units apart with parallel faces, a *constant* depth separation of ~5 should
put min|d| far above 2e-7. If such a scene still reports min|d| = 0, either an overlap of
positive area exists where the two depth functions cross (possible only if the planes are not
parallel after the camera rotation), or the instrument returns 0 for a degenerate overlap.

`gap_over_overlap` returns (0.0, 0.0) when `overlap_poly` comes back empty, and `face_pairs`
admits pairs by `_positive_area_overlap` (SAT) plus a >= 1 px clip area -- two different tests.
This prints each pair's own area, its clip-polygon area, and whether the two planes are
parallel, so the two cases separate.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_gate3.py
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402
from measure_final import clean_scenes  # noqa: E402

sys.path.insert(0, str(N.REPO / ".scratch/4503-gauge-boundary"))
import gauge  # noqa: E402

TOL = 2 * 1e-7


def dump(spec, label, limit=14):
    prep = []
    for tri, color, comp in N.faces_of(spec):
        plane = N.vv.depth_plane(tri)
        if plane is not None:
            prep.append((tri, color, comp, plane, N.vv.bbox(tri)))
    rows = []
    for i, (tri_a, col_a, tag_a, pa, ba) in enumerate(prep):
        for tri_b, col_b, tag_b, pb, bb in prep[i + 1:]:
            if not N.vv.overlaps(ba, bb) or not N.vv._positive_area_overlap(tri_a, tri_b):
                continue
            poly = gauge.overlap_poly(tri_a, tri_b)
            clip_area = gauge._poly_area(poly) if poly else 0.0
            if clip_area < 1.0:
                continue
            lo, hi = gauge.gap_over_overlap(tri_a, pa, tri_b, pb)
            if lo > TOL:
                continue
            dp = max(abs(pa[k] - pb[k]) for k in range(3))
            rows.append((tag_a, tag_b, lo, hi, clip_area, dp))
    print(f"\n{label}: {len(rows)} below-tolerance pairs with clip area >= 1 px")
    print(f"  {'A':16s} {'B':16s} {'min|d|':>9s} {'max|d|':>9s} {'area':>7s} {'|Δplane|':>9s}")
    for r in sorted(rows, key=lambda r: -r[4])[:limit]:
        print(f"  {r[0]:16s} {r[1]:16s} {r[2]:9.2e} {r[3]:9.2e} {r[4]:7.1f} {r[5]:9.2e}")
    parallel = sum(1 for r in rows if r[5] < 1e-12)
    print(f"  planes parallel (|Δplane| < 1e-12): {parallel}/{len(rows)}")
    print(f"  min area among them: {min((r[4] for r in rows), default=0):.2f} px")
    return rows


def main():
    dump(N.load(N.SHIPPED), "shipped keeper")
    for name, spec in clean_scenes():
        if name in ("twobox gap=5 tilt=0", "twobox gap=5 tilt=20"):
            dump(spec, name)
    print(N.STEP_COMPLETE.format(name="measure_gate3", code=0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
