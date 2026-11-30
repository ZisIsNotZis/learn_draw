"""The criterion, tested as a falsifiable predicate across many scenes.

Measurements so far rule out the pre-registration's framing:

  * separating the contacting solids does not help -- at x+1e-4 there are ZERO uniform
    coplanar pairs left and the 10 key orders still give 5 pictures (`measure_contacts`);
  * separating them by 0.5 model units, one whole depth unit, still gives 5;
  * an isolated parallel pair never collapses either (`measure_threshold`);
  * with the tie-break switched off to bias=0 the orders disagree MORE, not less
    (`measure_bias_control`: shipped `boxes reverse` goes 19 px -> 46 px).

The mechanism that explains all four: d(p) = depth_a(p) - depth_b(p) is linear over
screen space, so over a convex overlap it either has constant sign (|d| >= m > 0, a
minimum at a vertex) or it crosses zero. When |d| stays below the clip tolerance
`EPS = 1e-7` on an open set, the halfspace clip and its complement stop being exact -- the
overlap is neither clearly in front nor clearly behind, and which face wins there depends
on input index. When d crosses zero, only a thin band is in that regime, but a band is
enough to change pixels, and no rigid displacement deletes it: two non-parallel planes
always intersect somewhere.

So the criterion to test is per PAIR, not per solid:

    key-order invariant  <=>  every pair of faces from different parts whose projected
                              overlap has positive area has min|d| > 2*EPS over it

That is a claim with a sign: it must be TRUE for scenes that measure 1 picture and FALSE
for scenes that measure more. It is tested below on the synthetic pairs and both
committed studies. If it fails to separate the two groups, it is reported as failed --
the branch that says "no useful criterion exists" is a legitimate outcome.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_criterion.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402
from measure_depth_gap import shifted  # noqa: E402
from measure_threshold import scene as pair_scene  # noqa: E402
from measure_synth import scene as two_box  # noqa: E402

TOL = 2 * 1e-7  # 2*EPS: the clip tolerance, not the bias

SCENES = []
for _name, _path in (("shipped", gauge.SHIPPED), ("candidate", gauge.CANDIDATE)):
    _spec = gauge.load(_path)
    _part, _ = gauge.moved_part(_spec)
    for _dx in (0.0, 1e-4, 1e-2, 0.1, 0.5):
        SCENES.append((f"{_name} nut x+{_dx:g}", shifted(_spec, _part, "x", _dx)))
for _t in (0.0, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1):
    SCENES.append((f"isolated t={_t:g}", pair_scene(_t)))
for _gap, _tilt in ((0.0, 0.0), (0.0, 20.0), (1e-2, 0.0), (1e-2, 20.0), (1.0, 0.0)):
    SCENES.append((f"twobox g={_gap:g} tilt={_tilt:g}", two_box(_gap, crossing=_tilt)))


def classes(spec):
    reps = []
    for _n, v in gauge.variants(spec):
        m = gauge.picture(v)
        for r in reps:
            if int((m ^ r).sum()) == 0:
                break
        else:
            reps.append(m)
    return len(reps)


def criterion(spec, tol=TOL, cross_part_only=True):
    """(passes, worst pair, worst min|d|, number of pairs below tol)."""
    worst, worst_gap, below = None, float("inf"), 0
    for tag_a, tag_b, lo, _hi, _area in gauge.face_pairs(spec, cross_part_only=cross_part_only):
        if lo < worst_gap:
            worst_gap, worst = lo, f"{tag_a}|{tag_b}"
        if lo <= tol:
            below += 1
    return below == 0, worst, worst_gap, below


def main():
    rows = []

    def add(label, spec, cross_part_only=True):
        ok, worst, gap, below = criterion(spec, cross_part_only=cross_part_only)
        n = classes(spec)
        rows.append((label, n, ok, gap, below, worst))
        return rows[-1]

    for label, spec in SCENES:
        add(label, spec)

    print("=" * 100)
    print(f"criterion: every cross-part overlap must have min|d| > {TOL:g}")
    print("=" * 100)
    print(f"  {'scene':30s} {'classes':>8s} {'passes':>7s} {'min|d|':>11s} {'pairs<tol':>10s}"
          f" {'worst pair':>28s}")
    for label, n, ok, gap, below, worst in rows:
        print(f"  {label:30s} {n:8d} {'yes' if ok else 'no':>7s} {gap:11.3e} {below:10d}"
              f" {str(worst)[:28]:>28s}")

    print()
    def report(tag, rs):
        agree = sum(1 for _l, n, ok, _g, _b, _w in rs if (n == 1) == ok)
        fp = [r[0] for r in rs if r[2] and r[1] != 1]
        fn = [r[0] for r in rs if (not r[2]) and r[1] == 1]
        print(f"  [{tag}] matches (classes==1) == passes: {agree}/{len(rs)}")
        print(f"  [{tag}] passes but picture flips: {len(fp)} {fp[:4] or ''}")
        print(f"  [{tag}] stable but criterion fails: {len(fn)} {fn[:4] or ''}")
        return len(fn), len(fp)

    print()
    report("cross-part pairs only", rows)

    # The renderer's tie-break is global: it compares every face with every other face
    # and never looks at component names. So the criterion has to be global too.
    print()
    print("=" * 100)
    print(f"same criterion, ALL face pairs (including nested boxes inside one part)")
    print("=" * 100)
    print(f"  {'scene':30s} {'classes':>8s} {'passes':>7s} {'min|d|':>11s} {'pairs<tol':>10s}")
    all_rows = []
    for label, spec in SCENES:
        ok, worst, gap, below = criterion(spec, cross_part_only=False)
        n = classes(spec)
        all_rows.append((label, n, ok, gap, below, worst))
        print(f"  {label:30s} {n:8d} {'yes' if ok else 'no':>7s} {gap:11.3e} {below:10d}")
    fn, fp = report("all pairs", all_rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
