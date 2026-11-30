"""Picks the displacement axis by AMENDMENT-1 section 2: the axis that actually separates.

The pre-registration said +z. That is wrong whenever the shared contact plane contains z,
and it is measurably wrong on both committed studies: sliding `nut` along z by 1e-4 .. 9
model units leaves all four coplanar pairs coplanar, while sliding along x by 1e-4
separates all of them (AMENDMENT-1 section 1, receipt quoted there).

Rule, fixed before any sweep ran:

  1. for each of the 6 signed axis directions, offset the chosen part by a probe distance
     and recompute the minimum uniform-coplanar gap (`gap_max <= tol`);
  2. take the direction with the largest such minimum;
  3. ties break by axis order x,y,z, then + before -.

If no direction leaves no coplanar pair at 1e-4, the slice is FAIL-AXIS: report that and
stop, rather than quoting a boundary number that means nothing.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402

PROBE = 1e-4
AXES = ("x", "y", "z")


def _shifted(spec, part, axis, amount):
    import copy
    out = copy.deepcopy(spec)
    k = AXES.index(axis)
    for box in out["parts"][part]["boxes"].values():
        at = list(box.get("at", [0, 0, 0]))
        at[k] = at[k] + amount
        box["at"] = at
    return out


def separating_power(spec, part, axis, amount, tol=1e-9):
    """Smallest uniform-coplanar depth gap left after moving `part` by `amount` along axis.

    Returns None when no uniform-coplanar pair remains -- i.e. fully separated.
    """
    moved = _shifted(spec, part, axis, amount)
    gaps = [hi for _a, _b, _lo, hi, _area in gauge.face_pairs(moved) if hi <= tol]
    return min(gaps) if gaps else None


def choose_axis(spec, part, probe=PROBE):
    """-> (axis, signed amount, table of readings)."""
    table = []
    for axis in AXES:
        for sign in (+1, -1):
            amount = sign * probe
            power = separating_power(spec, part, axis, amount)
            table.append((axis, amount, power))
    # power is None when the pair is FULLY separated, which is the best outcome, so it
    # must sort first. Ranking it below a residual gap picks a non-separating axis --
    # exactly the bug this comment is here to prevent recurring.
    best = None
    for axis, amount, power in table:
        key = (1 if power is None else 0,
               power if power is not None else 0.0,
               -AXES.index(axis),
               1 if amount > 0 else 0)
        if best is None or key > best[0]:
            best = (key, axis, amount)
    _, axis, amount = best
    return axis, amount, table


def main():
    for label, path in (("shipped", gauge.SHIPPED), ("candidate", gauge.CANDIDATE)):
        spec = gauge.load(path)
        part, _tally = gauge.moved_part(spec)
        print(f"\n{'=' * 74}\n{label}: moving `{part}`\n{'=' * 74}")
        print(f"  probe displacement: {PROBE:g} model units")
        print(f"  {'axis':>6s} {'min coplanar gap left':>24s}")
        axis, amount, table = choose_axis(spec, part)
        for ax, amt, power in table:
            shown = "fully separated" if power is None else f"{power:.3e}"
            mark = "  <- chosen" if (ax, amt) == (axis, amount) else ""
            print(f"  {ax}{'+' if amt > 0 else '-'}    {shown:>24s}{mark}")
        ok = separating_power(spec, part, axis, amount) is None
        print(f"\n  chosen axis: {axis}{'+' if amount > 0 else '-'}   "
              f"{'separates' if ok else 'DOES NOT separate -> FAIL-AXIS'}")


if __name__ == "__main__":
    main()
