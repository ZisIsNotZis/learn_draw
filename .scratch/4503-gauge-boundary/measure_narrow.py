"""Is the gate ever green, and which pairs keep it red?

RESULT section 3 tabulates two forms of the predicate and reports "0 false positives" for the
global one. That number was read as "the direction is right". It is not: a gate that is red on
every scene tried has no false positives for the same reason a stopped clock is never fast.
This script counts, per scene, the below-tolerance pairs under four classifiers, so the reader
can see which pairs carry the red and whether removing them leaves a form that is ever green.

Classifiers (all on pairs whose projected overlap is >= 1 px, tolerance 2*EPS = 2e-7):
  A  all face pairs                          -- the form RESULT section 3 recommends
  C  faces from different parts             -- the form RESULT section 3 rejects
  R  faces differing in data-part tag OR fill -- "different component or colour"
  T  faces differing in data-part tag only    -- "different box"
  S  same tag, different fill                -- the residue R leaves behind
  U  max|d| <= tolerance over the whole overlap -- "|d| is inside the window on an open set"

A box emits 12 triangles from 6 quads with six distinct tones, so its own faces DO differ in
colour. That is why R cannot exclude them and why R, not A, is the form that stays red.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_narrow.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import vector_visibility as vv  # noqa: E402
import gauge  # noqa: E402
import measure_criterion as MC  # noqa: E402

TOL = MC.TOL
MIN_AREA = 1.0


def counted_pairs(spec, min_area=MIN_AREA):
    """Every overlapping triangle pair: (tag_a, fill_a, tag_b, fill_b, min|d|, max|d|, area)."""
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
            area = gauge.overlap_area_px(tri_a, tri_b)
            if area < min_area:
                continue
            lo, hi = gauge.gap_over_overlap(tri_a, pa, tri_b, pb)
            out.append((ta, fa, tb, fb, lo, hi, area))
    return out


def counts(spec):
    every = counted_pairs(spec)
    below = [r for r in every if r[4] <= TOL]
    whole = [r for r in every if r[5] <= TOL]
    return dict(
        U=len(whole),
        A=len(below),
        C=sum(1 for r in below if gauge.part_of(r[0]) != gauge.part_of(r[2])),
        R=sum(1 for r in below if (r[0], r[1]) != (r[2], r[3])),
        T=sum(1 for r in below if r[0] != r[2]),
        S=sum(1 for r in below if r[0] == r[2] and r[1] != r[3]),
        below=below,
        whole=whole,
    )


FORMS = (
    ("A", "all face pairs", lambda d: d["A"]),
    ("C", "faces from different parts", lambda d: d["C"]),
    ("R", "faces differing in tag or fill", lambda d: d["R"]),
    ("T", "faces differing in data-part tag", lambda d: d["T"]),
    ("S", "same tag, different fill (residue)", lambda d: d["S"]),
    ("U", "whole overlap inside the window (max|d| <= tolerance)", lambda d: d["U"]),
)


def one_box(size, pitch, turn=0.0):
    """One solid alone: 12 triangles, six fills, and no other part to be compared against."""
    return {
        "frame": [400, 300],
        "background": "#e9edef",
        "camera": {"origin": [200.0, 150.0], "scale": 6.1, "yaw": 20.0, "pitch": pitch},
        "parts": {"solo": {"boxes": {"body": {"at": [0, 0, 0], "size": size,
                                                 "fill": "#8a5a2c", "turn": turn}}}},
    }


def main():
    print("=" * 92)
    print(f"below-tolerance face pairs per scene, by classifier (tolerance {TOL:g}, "
          f"overlap floor {MIN_AREA:g} px)")
    print("=" * 92)
    head = (f"  {'scene':28s} {'classes':>7s} {'A all':>6s} {'C cross':>7s} {'R tag|fill':>10s} "
            f"{'T tag':>6s} {'S same-tag':>10s} {'U whole':>8s}")
    print(head)
    print("  " + "-" * (len(head) - 2))
    rows = []
    for label, spec in MC.SCENES:
        n = MC.classes(spec)
        d = counts(spec)
        rows.append((label, n, d))
        print(f"  {label:28s} {n:7d} {d['A']:6d} {d['C']:7d} {d['R']:10d} "
              f"{d['T']:6d} {d['S']:10d} {d['U']:8d}")

    print()
    print("=" * 92)
    print("each classifier as a gate: green <=> zero below-tolerance pairs of that class")
    print("=" * 92)
    for key, name, get in FORMS:
        green = [lab for lab, _n, d in rows if get(d) == 0]
        agree = sum(1 for _lab, n, d in rows if (n == 1) == (get(d) == 0))
        fp = [lab for lab, n, d in rows if get(d) == 0 and n != 1]
        fn = [lab for lab, n, d in rows if get(d) > 0 and n == 1]
        print(f"\n{key}  {name}")
        print(f"  green on {len(green)}/{len(rows)} scenes"
              + (f": {green}" if 0 < len(green) <= 8 else ""))
        print(f"  agrees with (classes == 1): {agree}/{len(rows)}")
        print(f"  green but picture flips (false positive): {len(fp)} {fp[:5]}")
        print(f"  stable but gate red    (false negative): {len(fn)} {fn[:5]}")

    print()
    print("=" * 92)
    print("one solid alone (12 triangles, 6 fills): can same-box pairs ever flip a picture?")
    print("=" * 92)
    print(f"  {'size':>16s} {'pitch':>6s} {'turn':>6s} {'classes':>8s} {'A':>4s} {'R':>4s} "
          f"{'T':>4s}")
    flipped = 0
    for size in ([30, 26, 26], [30, 26, 2], [30, 26, 0.5]):
        for pitch in (16.0, 28.0, 45.0):
            for turn in (0.0, 20.0):
                spec = one_box(size, pitch, turn)
                n = MC.classes(spec)
                d = counts(spec)
                flipped += n != 1
                print(f"  {str(size):>16s} {pitch:6.1f} {turn:6.1f} {n:8d} {d['A']:4d} "
                      f"{d['R']:4d} {d['T']:4d}")
    print(f"\n  lone-box scenes with more than one picture: {flipped}")

    print()
    print("=" * 92)
    print("the pairs that keep R red in the shipped scene, first eight")
    print("=" * 92)
    spec = MC.SCENES[0][1]
    for ta, fa, tb, fb, lo, hi, area in [r for r in counted_pairs(spec) if r[4] <= TOL][:8]:
        print(f"  {ta:>12s} {fa} | {tb:<12s} {fb} min|d|={lo:.3e} "
              f"max|d|={hi:.3e} area={area:8.3f}px2")
    print("@@STEP-COMPLETE@@ measure_narrow exit=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
