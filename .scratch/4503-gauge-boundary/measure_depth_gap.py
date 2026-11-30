"""The boundary sweep (PREREGISTRATION section 3, axis per AMENDMENT-1).

For each committed study: move the chosen part along the chosen axis by controlled
amounts, run all 10 key orders at each amount, and report

  * how many distinct PICTURES the 10 orders produce (1 = key-order invariant)
  * how much the picture moved versus the unmoved study, in 1x pixels (readability cost)

Then bisect for the smallest separation at which 10 orders collapse to 1 picture, which
is the boundary `X` the pre-registration asks for. `X` is a depth number, so it is also
reported divided by |depth gradient| -- that quotient is camera independent.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_depth_gap.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402
from measure_axis import choose_axis  # noqa: E402
import numpy as np  # noqa: E402

GRID = [0.0] + [m * 10 ** k for k in range(-6, 0) for m in (1, 2, 5)]
AXES = ("x", "y", "z")


def shifted(spec, part, axis, amount):
    import copy
    out = copy.deepcopy(spec)
    k = AXES.index(axis)
    for box in out["parts"][part]["boxes"].values():
        at = list(box.get("at", [0, 0, 0]))
        at[k] = at[k] + amount
        box["at"] = at
    return out


def class_count(spec):
    """Distinct pictures across the 10 key orders, and the spreads of the row."""
    masks = [gauge.picture(s) for _n, s in gauge.variants(spec)]
    reps = []
    for m in masks:
        for r in reps:
            if int((m ^ r).sum()) == 0:
                break
        else:
            reps.append(m)
    return len(reps), masks


def cost_px(spec, base_mask):
    """Worst-case picture change vs the unmoved study across the 10 orders."""
    return max(int((gauge.picture(s) ^ base_mask).sum()) for _n, s in gauge.variants(spec))


def sweep(spec, part, axis, sign):
    base_mask = gauge.picture(spec)
    rows = []
    for amount in GRID:
        moved = shifted(spec, part, axis, sign * amount)
        n, _ = class_count(moved)
        rows.append((amount, n, cost_px(moved, base_mask)))
    return rows


def bisect_meeting_point(spec, part, axis, sign, hi):
    """Smallest amount in (0, hi] whose 10 key orders collapse to a single picture.

    Precondition: the grid found a `hi` that is invariant and some `lo` that is not.
    """
    lo = 0.0
    if class_count(shifted(spec, part, axis, sign * hi))[0] != 1:
        return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if class_count(shifted(spec, part, axis, sign * mid))[0] == 1:
            hi = mid
        else:
            lo = mid
        if hi - lo <= 1e-3 * hi:
            break
    return hi


def main():
    for label, path in (("shipped keeper", gauge.SHIPPED),
                        ("candidate keeper2", gauge.CANDIDATE)):
        spec = gauge.load(path)
        part, _ = gauge.moved_part(spec)
        axis, amount, _table = choose_axis(spec, part)
        sign = 1.0 if amount > 0 else -1.0
        grad = gauge.depth_gradient(spec)
        gnorm = sum(g * g for g in grad) ** 0.5
        per_unit = abs(grad[AXES.index(axis)])

        print(f"\n{'=' * 78}\n{label}   moving `{part}` along {axis}{'+' if sign > 0 else '-'}"
              f"\n{'=' * 78}")
        print(f"  |depth gradient| = {gnorm:.4f};  along {axis}: {per_unit:.4f} "
              f"depth units per model unit")
        print(f"  {'sep (model)':>12s} {'depth sep':>11s} {'classes':>8s} {'cost px':>8s}")
        rows = sweep(spec, part, axis, sign)
        for amount, n, cost in rows:
            print(f"  {amount:12.3g} {amount * per_unit:11.3g} {n:8d} {cost:8d}")

        at_zero = rows[0][1]
        if at_zero == 1:
            print("\n  PREREGISTRATION branch C: the unmoved study is already 1 class.")
            print("  That contradicts #4482 8.1/8.2 (5 classes each) -> FAIL-INSTRUMENT.")
            continue

        # Boundary: smallest grid amount that is invariant, then bisected.
        candidates = [r for r in rows if r[1] == 1]
        if not candidates:
            print(f"\n  no grid point up to {GRID[-1]:g} model units gives 1 class.")
            print("  Boundary is above the grid -> widen the grid before quoting X.")
            continue
        first_ok = min(candidates)[0]
        x = bisect_meeting_point(spec, part, axis, sign, first_ok)
        cost_at_x = cost_px(shifted(spec, part, axis, sign * x), gauge.picture(spec))
        print(f"\n  boundary X = {x:.6g} model units along {axis}"
              f"  = {x * per_unit:.4g} depth units"
              f"  = {x * per_unit / gnorm:.4g} view-depth units")
        print(f"  cost at X: {cost_at_x} px changed (1x, worst order)")
        print(f"  branch: {'A (separable, cost <= 1 px)' if cost_at_x <= 1 else 'B (cost > 1 px: not separable)'}")


if __name__ == "__main__":
    main()
