"""What do `criterion(spec, cross_part_only=...)` and the page's two forms actually agree on?

RESULT section 3 tabulates "cross-part only" and "all face pairs". This checks the helper call
the page recommends against those two columns on the same 22 scenes, and against the two narrower
forms measured in `measure_narrow.py` (different `data-part` tag, different tag or fill). A
mismatch would make the quoted call measure something other than what the page says it does.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_form.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import gauge  # noqa: E402
import measure_criterion as MC  # noqa: E402

TOL = MC.TOL


def main():
    print("=" * 96)
    print(f"criterion(cross_part_only=...): which of the page's two forms does it compute? "
          f"(tolerance {TOL:g})")
    print("=" * 96)
    head = (f"  {'scene':26s} {'False':>6s} {'True':>6s} {'all':>6s} {'cross':>6s} "
            f"{'tag-diff':>9s} {'tag|fill':>9s}")
    print(head)
    print("  " + "-" * (len(head) - 2))
    mism_false = mism_true = 0
    for label, spec in MC.SCENES:
        _okF, _wF, _gF, below_false = MC.criterion(spec, cross_part_only=False)
        _okT, _wT, _gT, below_true = MC.criterion(spec, cross_part_only=True)
        rows = gauge.face_pairs(spec, cross_part_only=False)
        all_below = sum(1 for r in rows if r[2] <= TOL)
        cross_below = sum(1 for r in rows if r[2] <= TOL
                          and gauge.part_of(r[0]) != gauge.part_of(r[1]))
        tag_below = sum(1 for r in rows if r[2] <= TOL and r[0] != r[1])
        tagfill_below = sum(1 for r in rows if r[2] <= TOL
                            and _style(spec, r[0]) != _style(spec, r[1]))
        mism_false += below_false != all_below
        mism_true += below_true != cross_below
        print(f"  {label:26s} {below_false:6d} {below_true:6d} {all_below:6d} "
              f"{cross_below:6d} {tag_below:9d} {tagfill_below:9d}")

    print(f"\n  criterion(cross_part_only=False) differs from 'all face pairs': "
          f"{mism_false} of {len(MC.SCENES)} scenes")
    print(f"  criterion(cross_part_only=True)  differs from 'cross-part only': "
          f"{mism_true} of {len(MC.SCENES)} scenes")
    print("\n@@STEP-COMPLETE@@ measure_form exit=0")
    return 0


_STYLE_CACHE = {}


def _style(spec, tag):
    """(fill) of the face with this tag, looked up once per scene."""
    key = id(spec)
    if key not in _STYLE_CACHE:
        _STYLE_CACHE[key] = {t: f for _tri, f, t in gauge.faces(spec)}
    return _STYLE_CACHE[key].get(tag)


if __name__ == "__main__":
    sys.exit(main())
