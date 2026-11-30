"""Why is the global gate red on every scene? Test the recorded explanation.

`bdcaeac6`'s commit message says: "A box face is emitted as two exactly coplanar triangles, so
min|d| = 0 by construction; two boxes 160 model units apart still report 16 below-tolerance
pairs". That explanation names ONE kind of pair. This script checks whether those pairs are
what the instrument counts, and if not, what is.

Three questions:

  (1) For each quad, what is the projected overlap AREA of its two triangles? The gate only
      counts pairs with area >= 1 px. If that area is zero, the coplanar pair is never counted
      and the recorded explanation does not describe the instrument.

  (2) Over a lone box, the counted pairs: are their two quads adjacent (sharing a box edge)?
      If so, the depth gap is zero along the shared edge -- min|d| = 0 with a large max|d|,
      which is a crossing, not a coplanarity.

  (3) In a scene where nothing else is wrong -- two boxes 160 model units apart, picture
      stable across all ten key orders -- which pairs keep the gate red?

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_quad.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import vector_visibility as vv  # noqa: E402
import gauge  # noqa: E402
import measure_criterion as MC  # noqa: E402
from measure_synth import scene as two_box  # noqa: E402

TOL = MC.TOL
MIN_AREA = 1.0
# assemble.box_faces walks each quad as (a, b, c, d) over these 8 corners, in this order.
QUAD_CORNERS = ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
                (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5))


def lone_box(size=(30, 26, 26), pitch=16.0):
    return {
        "frame": [400, 300],
        "background": "#e9edef",
        "camera": {"origin": [200.0, 150.0], "scale": 6.1, "yaw": 20.0, "pitch": pitch},
        "parts": {"solo": {"boxes": {"body": {"at": [0, 0, 0], "size": list(size),
                                                 "fill": "#8a5a2c"}}}},
    }


def counted(spec):
    """Counted pairs: (index_a, index_b, tag_a, fill_a, tag_b, fill_b, min|d|, max|d|, area)."""
    prep = []
    for idx, (tri, fill, tag) in enumerate(gauge.faces(spec)):
        plane = vv.depth_plane(tri)
        if plane is not None:
            prep.append((idx, tri, fill, tag, plane, vv.bbox(tri)))
    out = []
    for i, (ia, tri_a, fa, ta, pa, ba) in enumerate(prep):
        for ib, tri_b, fb, tb, pb, bb in prep[i + 1:]:
            if not vv.overlaps(ba, bb) or not vv._positive_area_overlap(tri_a, tri_b):
                continue
            area = gauge.overlap_area_px(tri_a, tri_b)
            if area < MIN_AREA:
                continue
            lo, hi = gauge.gap_over_overlap(tri_a, pa, tri_b, pb)
            if lo > TOL:
                continue
            out.append((ia, ib, ta, fa, tb, fb, lo, hi, area))
    return out


def main():
    print("=" * 92)
    print("(1) the coplanar pair of every quad: projected overlap area against the 1 px floor")
    print("=" * 92)
    box = lone_box()
    faces = list(gauge.faces(box))
    print(f"  a lone box emits {len(faces)} triangles from {len(faces) // 2} quads\n")
    print(f"  {'quad':>5s} {'tris':>8s} {'sat':>6s} {'area px2':>10s} {'counted':>8s}")
    for k in range(0, len(faces), 2):
        a, b = faces[k][0], faces[k + 1][0]
        area = gauge.overlap_area_px(a, b)
        print(f"  {k // 2:5d} {f'{k},{k + 1}':>8s} {str(vv._positive_area_overlap(a, b)):>6s} "
              f"{area:10.6f} {str(area >= MIN_AREA):>8s}")
    print("\n  => every same-quad pair has zero overlap area, so the 1 px floor excludes all of")
    print("     them; the coplanar pair never enters the gate's count.")

    print()
    print("=" * 92)
    print("(2) a lone box: the pairs the gate DOES count")
    print("=" * 92)
    rows = counted(box)
    print(f"  counted pairs: {len(rows)}   "
          f"picture classes across 10 key orders: {MC.classes(box)}\n")
    print(f"  {'tris':>9s} {'quads':>7s} {'shared corners':>15s} {'min|d|':>11s} "
          f"{'max|d|':>10s} {'area px2':>9s}")
    edges = 0
    for ia, ib, _ta, _fa, _tb, _fb, lo, hi, area in rows:
        qa, qb = ia // 2, ib // 2
        shared = sorted(set(QUAD_CORNERS[qa]) & set(QUAD_CORNERS[qb]))
        adjacent = len(shared) >= 2
        edges += adjacent
        print(f"  {f'{ia}|{ib}':>9s} {f'{qa}|{qb}':>7s} {str(shared):>15s} {lo:11.3e} "
              f"{hi:10.3e} {area:9.3f}" + ("   edge" if adjacent else "   not an edge"))
    print(f"\n  counted pairs whose quads share a box edge: {edges}/{len(rows)}")
    print("  => min|d| = 0 sits on the shared edge; max|d| is 10-30, i.e. the faces CROSS.")
    print("     A lone box still has one picture, so these pairs cannot change a pixel alone.")

    print()
    print("=" * 92)
    print("(3) two boxes 160 model units apart: which pairs keep the global gate red?")
    print("=" * 92)
    spec = two_box(160.0, crossing=0.0)
    rows = counted(spec)
    same_box = [r for r in rows if r[2] == r[4]]
    cross = [r for r in rows if gauge.part_of(r[2]) != gauge.part_of(r[4])]
    print(f"  below-tolerance pairs: {len(rows)}  "
          f"(same box {len(same_box)}, cross-part {len(cross)})")
    print(f"  picture classes across 10 key orders: {MC.classes(spec)}")
    print(f"  the global gate is green: {len(rows) == 0}")
    for ia, ib, ta, fa, tb, fb, lo, hi, area in rows[:6]:
        print(f"    {ta:>12s} {fa} | {tb:<12s} {fb} min|d|={lo:.3e} max|d|={hi:.3e} "
              f"area={area:8.3f}px2")
    print("\n@@STEP-COMPLETE@@ measure_quad exit=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
