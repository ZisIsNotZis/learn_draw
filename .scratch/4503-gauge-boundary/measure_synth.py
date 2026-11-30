"""Where exactly does the tie-break bite? A synthetic scene with one known crossing line.

PREREGISTRATION expected the boundary to be a rigid separation between two contacting
solids. Two measurements killed that framing:

  * moving `nut` off the contact plane by 1e-4 leaves ZERO uniform-coplanar pairs and
    still gives 5 pictures across the 10 key orders;
  * pushing the separation to 0.5 model units (one whole depth unit) still gives 5.

The mechanism that survives both facts: two faces with different orientations have
different depth PLANES, and two different linear functions over the same projected
region must cross somewhere inside it (unless the planes are parallel). On that line the
two faces are exactly equidistant, and the `bias` is what decides the winner there. A
rigid translation slides that line, it does not delete it.

So the question is not "how far apart must the solids be", it is "how far must the
depth-equal line be moved outside the visible overlap". This scene answers it with one
pair at a time, where the line's position is known analytically:

  two boxes, `front` deliberately crossing `back`, `front` displaced along +x by g.
  The crossing line sits at a screen location computable from the camera, so the measured
  class count can be checked against the predicted geometry rather than merely recorded.

usage: .venv/bin/python .scratch/4503-gauge-boundary/measure_synth.py
"""
import itertools
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gauge  # noqa: E402


def scene(gap, yaw=20.0, pitch=16.0, crossing=0.0):
    """Two slabs. `cross` sits `gap` further out in x; `slab` is the far one.

    `crossing` tilts the near slab about the screen-vertical by that many degrees, so its
    depth plane is not parallel to the other's and the two necessarily cross over their
    projected overlap.
    """
    return {
        "frame": [400, 300],
        "background": "#e9edef",
        "camera": {"origin": [200.0, 150.0], "scale": 6.1, "yaw": yaw, "pitch": pitch},
        "parts": {
            "back": {"boxes": {"body": {"at": [0, 0, -12], "size": [30, 26, 26],
                                        "fill": "#5d6b72"}}},
            "front": {"boxes": {"body": {"at": [gap, 0, 12], "size": [30, 26, 26],
                                         "fill": "#8a5a2c",
                                         "turn": crossing}}},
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


def gaps(spec):
    return sorted((lo, hi) for _a, _b, lo, hi, _area in gauge.face_pairs(spec))


def main():
    print("=" * 78)
    print("A. coplanar facing slabs (parallel planes), rigid separation along x")
    print("=" * 78)
    print(f"  {'gap':>10s} {'classes':>8s} {'gap_min range over overlaps':>30s}")
    for g in (0.0, 1e-6, 1e-5, 2e-5, 5e-5, 1e-4, 1e-3, 1e-2):
        s = scene(g)
        lo = min((p[0] for p in gaps(s)), default=0.0)
        hi = max((p[1] for p in gaps(s)), default=0.0)
        print(f"  {g:10.1e} {classes(s):8d} {f'{lo:.2e} .. {hi:.2e}':>30s}")

    print()
    print("=" * 78)
    print("B. tilted slabs (crossing planes): separation cannot remove the crossing")
    print("=" * 78)
    print(f"  {'gap':>10s} {'tilt':>7s} {'classes':>8s} {'min |gap| over overlap':>24s}")
    for gap, tilt in itertools.product((0.0, 1e-3, 1e-1, 1.0), (0.0, 5.0, 20.0)):
        s = scene(gap, crossing=tilt)
        lo = min((p[0] for p in gaps(s)), default=0.0)
        print(f"  {gap:10.1e} {tilt:7.1f} {classes(s):8d} {lo:24.2e}")


if __name__ == "__main__":
    main()
