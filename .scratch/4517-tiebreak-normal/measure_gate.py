"""Step 1: the #4516 criterion as an executable gate, red on both delivered scenes.

This is deliberately run BEFORE any patch and re-run AFTER it. The pre-registration predicts
the counts do not move (P5): the predicate measures scene geometry, not tie-break policy.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_gate.py
exit 0 = gate green (claimable), 1 = gate red (not claimable), 2 = instrument error
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize  # noqa: E402

TOL = 2 * 1e-7  # 2*EPS, the clip tolerance -- not the bias


def gate(spec, tol=TOL):
    """(passes, n_pairs_below, worst_pair, worst_min_abs_d).

    Global form (cross_part_only=False), which #4516 measured at 0 false positives / 2 false
    negatives. The cross-part form had 6 false positives, so it is not used as a gate.
    """
    sys.path.insert(0, str(normalize.REPO / ".scratch/4503-gauge-boundary"))
    import gauge  # noqa: E402  committed instrument
    worst, worst_gap, below = None, float("inf"), 0
    for tag_a, tag_b, lo, _hi, _area in gauge.face_pairs(spec, cross_part_only=False):
        if lo < worst_gap:
            worst_gap, worst = lo, f"{tag_a}|{tag_b}"
        if lo <= tol:
            below += 1
    return below == 0, below, worst, worst_gap


def main():
    rows = []
    for label, path in (("shipped keeper.yaml", normalize.SHIPPED),
                        ("candidate keeper2.yaml", normalize.CANDIDATE)):
        spec = normalize.load(path)
        ok, below, worst, worst_gap = gate(spec)
        rows.append((label, ok, below, worst, worst_gap))
        print(f"{label:24s} gate={'GREEN' if ok else 'RED  '}  pairs<{TOL:g}: {below:4d}  "
              f"worst {worst}  min|d|={worst_gap:.3e}")
    red = [r for r in rows if not r[1]]
    print(f"\nGATE: {'PASS' if not red else 'FAIL'}  ({len(red)}/2 scenes below tolerance)")
    print("EXPECTED (PREREG P5): 134 and 107 pairs, both RED, before AND after the patch.")
    print(f"EXIT={0 if not red else 1}")
    print(normalize.STEP_COMPLETE.format(name="measure_gate", code=0 if not red else 1))
    return 0 if not red else 1


if __name__ == "__main__":
    sys.exit(main())
