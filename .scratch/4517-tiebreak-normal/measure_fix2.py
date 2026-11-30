"""Does canonical bias + canonical traversal converge the 10 key orders?

`measure_carrier.py` showed the picture still moves 11-112 px when only the traversal order of
the sequential boolean pipeline changes, with the bias already canonical. So there are two
carriers, not one:

  C1  the bias sign (fixed by canonical rank -- PREREGISTRATION shape B)
  C2  the traversal order of `prepared` (i.e. which cut is applied first)

C2 is irreducible while the pipeline is "start from the face, subtract every other face in
list order": each cut re-derives vertices through `EPS`, so cutting by A then B leaves slivers
the reverse order does not. If C2 is what P1 tripped on, then making the traversal canonical
too makes the algorithm a function of the face SET -- and the 10 orders must agree exactly.

This script measures exactly that. It is a diagnostic: it does not edit `scripts/`.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_fix2.py
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402
from measure_carrier import fragments_ordered  # noqa: E402


def svg_fixed(spec):
    """Canonical bias + traversal in canonical rank order."""
    width, height, background, faces = N.assemble.scene(copy.deepcopy(spec))
    rank = N.ranks(faces)
    traversal = sorted(range(len(faces)), key=lambda i: rank[i])
    groups = {}
    for poly, color, comp in fragments_ordered(faces, rank, traversal):
        groups.setdefault((comp, color), []).append(poly)
    return N._svg(width, height, background, groups)


def main():
    bad = 0
    for label, path in (("shipped", N.SHIPPED), ("candidate", N.CANDIDATE)):
        spec = N.load(path)
        print(f"\n{'=' * 76}\n{label}: canonical bias + canonical traversal\n{'=' * 76}")
        pics, svgs = [], []
        for name, variant in N.variants(spec):
            svg = svg_fixed(variant)
            svgs.append((name, svg))
            pics.append((name, N.picture_mask(svg), N.picture_rgb(svg)))
        by_mask = N.classes([(n, m) for n, m, _c in pics])
        by_rgb = N.classes([(n, c) for n, _m, c in pics])
        by_bytes = len({svg for _n, svg in svgs})
        print(f"  mask classes={len(by_mask)}   rgb classes={len(by_rgb)}   "
              f"distinct SVG bytes={by_bytes}")
        if len(by_mask) > 1:
            base = N.picture_mask(svgs[0][1])
            for rep in by_mask:
                for name in rep[0]:
                    other = dict(svgs)[name]
                    print(f"    {name:22s} vs file order: {N.diff_px(base, N.picture_mask(other))} px")
        ok = len(by_mask) == 1 and len(by_rgb) == 1
        bad += 0 if ok else 1
        print(f"  convergence: {'PASS (C2 was the second carrier)' if ok else 'STILL ORDER-DEPENDENT'}")

        ref = N.reference_picture(spec)
        bg = np_bg(spec)
        fixed_rgb = N.picture_rgb(svgs[0][1])
        shipped_rgb = N.picture_rgb(N.svg_shipped(spec))
        ref_mask = (ref != bg).any(axis=2)
        d_fixed = N.diff_px((fixed_rgb != bg).any(axis=2), ref_mask)
        d_ship = N.diff_px((shipped_rgb != bg).any(axis=2), ref_mask)
        print(f"  vs independent judge R: shipped {d_ship} px, fixed {d_fixed} px")
    print(f"\nscenes still order-dependent: {bad}")
    print(f"EXIT={1 if bad else 0}")
    print(N.STEP_COMPLETE.format(name="measure_fix2", code=1 if bad else 0))
    return 1 if bad else 0


def np_bg(spec):
    import numpy as np
    _w, _h, background, _f = N.assemble.scene(copy.deepcopy(spec))
    return np.array([int(background[i:i + 2], 16) for i in (1, 3, 5)], dtype=np.uint8)


if __name__ == "__main__":
    sys.exit(main())
