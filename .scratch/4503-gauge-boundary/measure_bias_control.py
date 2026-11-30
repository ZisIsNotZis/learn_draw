"""N1: with the tie-break removed, do the 10 key orders collapse to ONE picture?

The sweep in measure_depth_gap.py found something the pre-registration did not expect:
after moving `nut` off the contact plane by 1e-4 -- at which point `measure_contacts.py`
reports ZERO uniform-coplanar pairs left -- the 10 key orders still produced 5 distinct
pictures. Pushing the separation to 0.5 model units (one whole depth unit, 328 px of
picture change) did not fix it either.

That points at a different carrier of the tie-break than exact coplanarity: two faces
whose depth planes CROSS over their projected overlap have a line of exactly equal
depth that no rigid translation can remove. If so, the renderer's order dependence is
not a contact problem at all -- it is an interpenetration problem.

N1 decides this, and it was written into the pre-registration before any of this ran:
set bias = 0 in a verbatim copy of visible_fragments (repo file untouched) and re-measure
the class count.

  prediction (pre-registered): bias = 0 -> 1 class.
  if it stays >= 2 with bias = 0 -> FAIL-CAUSE, and #4482 section 8.3's causal claim
  ("the bias is the cause") is incomplete.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_bias_control.py
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402
from measure_depth_gap import shifted  # noqa: E402
from measure_contacts import surviving  # noqa: E402


def classes_by_bias(spec, bias):
    """Distinct pictures across the 10 key orders, using the parameterised tie-break."""
    reps = []
    names = []
    for name, variant in gauge.variants(spec):
        m = gauge.picture_from_svg(gauge.svg_with(variant, bias))
        names.append(name)
        for r in reps:
            if int((m ^ r).sum()) == 0:
                break
        else:
            reps.append(m)
    return len(reps)


def part_disagreement(spec, bias, order):
    """Which parts' pixels differ between file order and `order`, at this bias."""
    a = gauge.tag_polys(spec)
    ma = gauge.picture_from_svg(gauge.svg_with(spec, bias))
    mb = gauge.picture_from_svg(gauge.svg_with(dict(gauge.variants(spec))[order], bias))
    diff = ma ^ mb
    if int(diff.sum()) == 0:
        return 0, []
    out = []
    for tag in sorted(a):
        m = gauge._raster(a[tag], 1)
        n = int((diff & m).sum())
        if n:
            out.append(f"{tag}={n}")
    return int(diff.sum()), out


def main():
    rows = []
    for label, path in (("shipped", gauge.SHIPPED), ("candidate", gauge.CANDIDATE)):
        spec = gauge.load(path)
        part, _ = gauge.moved_part(spec)
        print(f"\n{'=' * 78}\n{label}: N1 control\n{'=' * 78}")
        for note, moved in (("as shipped", spec),
                            (f"`{part}` x+1e-4 (no coplanar pairs left)",
                             shifted(spec, part, "x", 1e-4)),
                            (f"`{part}` x+0.1", shifted(spec, part, "x", 0.1))):
            surv = surviving(moved)
            n5 = classes_by_bias(moved, 1e-5)
            n0 = classes_by_bias(moved, 0.0)
            survived = ", ".join(sorted(surv)) or "none"
            verdict = "PASS" if n5 >= 2 and n0 == 1 else (
                "FAIL-CAUSE (bias=0 still >= 2 classes)" if n0 >= 2 else "no flip to explain")
            print(f"  {note}")
            print(f"    uniform-coplanar pairs: {survived}")
            print(f"    classes @bias=1e-5: {n5}    @bias=0: {n0}    {verdict}")
            rows.append((label, note, n5, n0, verdict))

        print("\n  where the orders disagree (bias=1e-5, vs file order):")
        for order in ("boxes reverse", "cotter reversed", "parts z-layered"):
            total, parts = part_disagreement(spec, 1e-5, order)
            print(f"    {order:20s} {total:4d} px   " + ", ".join(parts or ["identical"]))
        print("  same rows with the tie-break off (bias=0):")
        for order in ("boxes reverse", "cotter reversed", "parts z-layered"):
            total, parts = part_disagreement(spec, 0.0, order)
            print(f"    {order:20s} {total:4d} px   " + ", ".join(parts or ["identical"]))

    bad = [r for r in rows if r[4].startswith("FAIL")]
    print(f"\nN1 failures: {len(bad)}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
