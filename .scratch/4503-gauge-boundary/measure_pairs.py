"""Step 1 per PREREGISTRATION section 3: which faces are in coplanar contact, and N2.

Reads only committed studies. Prints:

  * overlapping cross-part face pairs, with the depth gap across each overlap
  * the parts in exact coplanar contact (|gap| <= 1e-9)
  * the part chosen by the pre-registered rule, and the tie tally
  * N2: file-order per-box areas against #4482 RESULT.md 8.1 / 8.2, tolerance 1 px

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_pairs.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402

# RESULT.md 8.1 / 8.2, FILE ORDER column. Columns are data-part tags (per box), 4x union / 16.
RECORDED = {
    "shipped": {"cotter.blade": 3073, "cotter.leg_dn": 3144, "cotter.leg_up": 3725,
                "nut.body": 11023, "pin.shaft": 33953},
    "candidate": {"cotter.blade": 5325, "cotter.leg_dn": 4633, "cotter.leg_up": 4756},
}


def main():
    failures = 0
    for label, path in (("shipped", gauge.SHIPPED), ("candidate", gauge.CANDIDATE)):
        spec = gauge.load(path)
        grad = gauge.depth_gradient(spec)
        norm = sum(g * g for g in grad) ** 0.5
        print(f"\n{'=' * 74}\n{label}: {Path(path).name}\n{'=' * 74}")
        print(f"  camera: {spec['camera']}")
        print(f"  depth gradient per model unit: ({grad[0]:+.4f}, {grad[1]:+.4f}, "
              f"{grad[2]:+.4f})   |g| = {norm:.4f}")

        pairs = gauge.face_pairs(spec)
        print(f"  overlapping cross-part face pairs (area >= 1 px): {len(pairs)}")
        print(f"  {'pair':44s} {'gap_min':>9s} {'gap_max':>9s} {'area':>8s}")
        for tag_a, tag_b, lo, hi, area in sorted(pairs, key=lambda r: (r[2], -r[4]))[:12]:
            print(f"  {tag_a + ' | ' + tag_b:44s} {lo:9.2e} {hi:9.2e} {area:8.1f}")

        for uniform, label2 in ((True, "uniform coplanar (same plane)"),
                                (False, "any contact (uniform + crossing)")):
            tally, areas = gauge.coplanar_tally(spec, uniform=uniform)
            print(f"\n  {label2}: {tally or 'none'}")
            if areas:
                print("  largest such overlap per part, px: "
                      + ", ".join(f"{k}={v:.0f}" for k, v in sorted(areas.items())))

        part, _ = gauge.moved_part(spec)
        print(f"  pre-registered choice -> move `{part}`" if part
              else "  pre-registered choice -> NONE (no coplanar contact)")

        print("  N2 (file order, 4x union / 16) vs RESULT.md 8.1/8.2:")
        for tag, want in RECORDED[label].items():
            got = gauge.tag_area(spec, tag)
            ok = abs(got - want) <= 1
            failures += 0 if ok else 1
            print(f"    {tag:16s} {got:6d} px   (recorded {want:6d})   "
                  f"{'OK' if ok else 'NOTE <- instrument differs; do not mix the two tables'}")
        print(f"  picture at 1x: {int(gauge.picture(spec).sum())} px painted")

    print(f"\nN2 failures: {failures}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
