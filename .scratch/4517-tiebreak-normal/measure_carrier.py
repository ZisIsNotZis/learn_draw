"""FAIL-SECOND-CARRIER diagnosis: with the bias made order-free, what still depends on input order?

`measure_patch.py` P1 expected 1 class from a canonical rank and measured mask=3, rgb=5.
So `bias` is not the only carrier. Two candidates remain, and they are separable:

  C2  the ORDER in which other faces cut a fragment (sequential `subtract_convex`) --
      the union should be the same, but every cut re-derives vertices through `EPS`, so the
      boundary moves by slivers and slivers paint at 1x.
  C3  the order of `groups` insertion in `_compound_path` / path emission, which would change
      SVG bytes without changing pixels (a byte-level carrier, not a picture-level one).

This script holds the tie-break canonical in both arms and changes ONLY the traversal order of
`prepared`. If the picture moves, C2 is real and no tie-break rule can fix it alone.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_carrier.py
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402


def fragments_ordered(faces, rank, traversal):
    """Canonical bias, but `prepared` visited in the caller's order (C2 probe)."""
    prepared = []
    for index, (tri, color, component) in enumerate(faces):
        plane = N.vv.depth_plane(tri)
        if plane is not None:
            prepared.append((index, tri, color, component, plane, N.vv.bbox(tri)))
    prepared = [prepared[i] for i in traversal]
    for index, tri, color, component, plane, box in prepared:
        fragments = [list(tri)]
        for other_index, other, _, _, other_plane, other_box in prepared:
            if (other_index == index or not N.vv.overlaps(box, other_box)
                    or not N.vv._positive_area_overlap(tri, other)):
                continue
            da = other_plane[0] - plane[0]
            db = other_plane[1] - plane[1]
            dc = other_plane[2] - plane[2]
            bias = 1e-5 if rank[other_index] < rank[index] else -1e-5
            cutter = N.vv.line_clip(list(other),
                                    lambda p: da * p[0] + db * p[1] + dc + bias, True)
            if len(cutter) < 3:
                continue
            nxt = []
            cut_box = N.vv.bbox(cutter)
            for frag in fragments:
                if N.vv.overlaps(N.vv.bbox(frag), cut_box):
                    nxt.extend(N.vv.subtract_convex(frag, cutter))
                else:
                    nxt.append(frag)
            fragments = nxt
            if not fragments:
                break
        for frag in fragments:
            yield frag, color, component


def svg_ordered(spec, traversal):
    width, height, background, faces = N.assemble.scene(copy.deepcopy(spec))
    rank = N.ranks(faces)
    groups = {}
    for poly, color, comp in fragments_ordered(faces, rank, traversal):
        groups.setdefault((comp, color), []).append(poly)
    return N._svg(width, height, background, groups)


def main():
    bad = 0
    for label, path in (("shipped", N.SHIPPED), ("candidate", N.CANDIDATE)):
        spec = N.load(path)
        faces = N.faces_of(spec)
        n = len(faces)
        rank = N.ranks(faces)
        arms = {
            "identity": list(range(n)),
            "reversed": list(range(n - 1, -1, -1)),
            "evens-then-odds": list(range(0, n, 2)) + list(range(1, n, 2)),
            "sorted by canonical rank": sorted(range(n), key=lambda i: rank[i]),
        }
        print(f"\n{'=' * 72}\n{label}: {n} faces, canonical bias in every arm, only traversal varies\n"
              f"{'=' * 72}")
        base = N.picture_mask(svg_ordered(spec, arms["identity"]))
        for name, trav in arms.items():
            m = N.picture_mask(svg_ordered(spec, trav))
            d = N.diff_px(base, m)
            bad += 1 if d else 0
            print(f"  {name:28s} picture vs identity: {d:5d} px")
        print("  -> equal pictures but different SVG bytes means the carrier is C3 (emission order);")
        print("     unequal pictures means C2 (sequential cut order) is a real second carrier.")
    print(f"\nC2 arms that moved the picture: {bad}")
    print(f"EXIT={1 if bad else 0}")
    print(N.STEP_COMPLETE.format(name="measure_carrier", code=1 if bad else 0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
