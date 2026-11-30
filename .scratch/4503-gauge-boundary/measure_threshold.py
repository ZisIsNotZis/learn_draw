"""The threshold, measured on one isolated pair (zero browser).

The real studies cannot answer "what separation is enough", because every offset there
either leaves a shared plane or creates a new contact (measure_contacts.py). So the
threshold is measured on a scene with exactly one face pair of interest:

  `far`  a small box, x in [-45,-35], y,z in [-10,10]
  `near` a bigger box whose -x face sits at -35 + t, y,z in [-20,20]

Different sizes mean no shared plane other than the deliberate one, and all remaining
cross-part pairs are parallel (no crossing lines). So the only tie-break carrier is that
one pair, whose depth gap is exactly |d(depth)/dx| * t = 2.0055 * t.

Reported: the smallest |t| at which 10 key orders give 1 picture. Converted to depth
units it is a number any later pre-registration can cite, and it is independent of the
camera because the bias lives in depth units, not pixels.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_threshold.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402


def scene(t):
    return {
        "frame": [400, 300],
        "background": "#e9edef",
        "camera": {"origin": [200.0, 150.0], "scale": 6.1, "yaw": 20.0, "pitch": 16.0},
        "parts": {
            "far": {"boxes": {"a": {"at": [-40, 0, 0], "size": [10, 20, 20],
                                    "fill": "#5d6b72"},
                              "b": {"at": [-40, 0, 0], "size": [6, 8, 8],
                                    "fill": "#8d9ca1"}}},
            "near": {"boxes": {"a": {"at": [-30 + t, 0, 0], "size": [10, 40, 40],
                                     "fill": "#8a5a2c"},
                               "b": {"at": [-30 + t, 0, 0], "size": [4, 10, 10],
                                     "fill": "#96642f"}}},
        },
    }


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


def min_gap(spec):
    return min((lo for _a, _b, lo, _h, _area in gauge.face_pairs(spec)), default=0.0)


def main():
    per_unit = 2.0055  # |d(depth)/dx| for this camera, printed by measure_pairs.py
    print("=" * 78)
    print("isolated parallel pair: flipping vs separation")
    print("=" * 78)
    print(f"  {'t (model)':>12s} {'depth gap':>12s} {'gap_min':>11s} {'classes':>8s}")
    rows = []
    for t in (0.0, 1e-7, 1e-6, 2e-6, 5e-6, 1e-5, 2e-5, 5e-5, 1e-4,
              2e-4, 5e-4, 1e-3, 2e-3, 5e-3, 1e-2, 5e-2, 1e-1):
        s = scene(t)
        n = classes(s)
        rows.append((t, abs(per_unit * t), min_gap(s), n))
        print(f"  {t:12.4g} {abs(per_unit * t):12.4g} {min_gap(s):11.4g} {n:8d}")

    ok = [r for r in rows if r[3] == 1]
    if ok:
        t_star = min(ok)[0]
        print(f"\n  smallest separating displacement: t = {t_star:g} model units")
        print(f"  => depth separation threshold  = {abs(per_unit * t_star):.4g} depth units")
    else:
        print("\n  no tested displacement gives 1 class -- the pair never stops flipping")

    print("\n  bisect the transition (classes leaves 2):")
    lo, hi = 0.0, 5e-3
    if classes(scene(hi)) != 1:
        print("    upper bound not invariant; widen")
    else:
        for _ in range(50):
            mid = (lo + hi) / 2
            if classes(scene(mid)) == 1:
                hi = mid
            else:
                lo = mid
            if hi - lo <= 1e-9:
                break
        print(f"    t_crit in [{lo:.6e}, {hi:.6e}] model units")
        print(f"    depth gap at t_crit: [{per_unit * lo:.6e}, {per_unit * hi:.6e}]")
        print(f"    bias is 1e-5, EPS is 1e-7 -> the window is 2e-5 depth units")
        print(f"    ratio depth_gap(hi) / 1e-5 = {per_unit * hi / 1e-5:.4f}")


if __name__ == "__main__":
    main()
