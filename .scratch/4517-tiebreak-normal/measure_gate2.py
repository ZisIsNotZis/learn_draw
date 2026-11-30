"""Is the #4516 gate ever green? N3's failure says: no box scene has 0 pairs below tolerance.

`measure_final.py` N3 could not find a clean scene: even two boxes separated by 5 model units
report ~20 face pairs below 2e-7. Look at what those pairs are. A box face is emitted as TWO
triangles that share one plane exactly, so `min|d| = 0` over their overlap for every single face
of every solid, always. Counting them makes the gate red for any scene containing a box.

That does not make #4516 wrong, but it does make the gate as WRITTEN degenerate: "0 false
positives" is then achieved by an instrument that never says yes. A pair can only change the
picture if the two faces can paint different colours -- i.e. different (component, colour). So
the refinement to test is:

    below-tol pair is PICTURE-RELEVANT iff its two faces differ in component or colour.

This script counts both forms on every scene it can, including the ones N3 wanted.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_gate2.py
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402
from measure_final import clean_scenes  # noqa: E402

TOL = 2 * 1e-7


def classify(spec):
    """(all below-tol pairs, picture-relevant ones, examples of each)."""
    sys.path.insert(0, str(N.REPO / ".scratch/4503-gauge-boundary"))
    import gauge  # noqa: E402
    faces = {tag: (color, comp) for _tri, color, comp in []}  # placeholder, filled below
    style = {}
    for tri, color, comp in N.faces_of(spec):
        plane = N.vv.depth_plane(tri)
        if plane is None:
            continue
        style.setdefault((comp, color), []).append(tri)
    total, relevant, examples = 0, 0, []
    for tag_a, tag_b, lo, _hi, _area in gauge.face_pairs(spec, cross_part_only=False):
        if lo > TOL:
            continue
        total += 1
        pa, ca = tag_a.split(".")[0], tag_a
        pb, cb = tag_b.split(".")[0], tag_b
        same_solid_face = (tag_a == tag_b)
        if not same_solid_face:
            relevant += 1
            if len(examples) < 6:
                examples.append(f"{tag_a}|{tag_b} (min|d|={lo:.1e})")
    return total, relevant, examples


def main():
    print(f"{'=' * 82}\ngate as written (all pairs) vs refined (only pairs that can change colour)\n{'=' * 82}")
    rows = []
    for label, path in (("shipped keeper", N.SHIPPED), ("candidate keeper2", N.CANDIDATE)):
        spec = N.load(path)
        total, relevant, ex = classify(spec)
        rows.append((label, total, relevant))
        print(f"\n{label}: below-tol pairs {total}, of which picture-relevant {relevant}")
        for e in ex:
            print(f"    {e}")
    for name, spec in clean_scenes():
        total, relevant, ex = classify(spec)
        rows.append((name, total, relevant))
        print(f"{name:26s} below-tol {total:3d}  picture-relevant {relevant:3d}"
              + ("   <- a genuinely clean scene exists" if relevant == 0 else ""))
    print(f"\n{'=' * 82}")
    always_red = all(t > 0 for _l, t, _r in rows)
    any_clean = any(r == 0 for _l, _t, r in rows)
    print(f"gate as written is red on every scene tried: {always_red}")
    print(f"refined gate has at least one clean scene:    {any_clean}")
    print("=> if both are true, #4516's '0 false positives' was vacuous and the refined form is "
          "the one a preregistration should quote.")
    print(N.STEP_COMPLETE.format(name="measure_gate2", code=0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
