"""P5 (gate unchanged after the patch), N3 (no change where there is no disease), and out/.

P5: the gate reads scene geometry, and this slice edits nothing under `scripts/`, so the counts
    should be identical before and after by construction. It is re-run here rather than asserted.

N3: on a scene where every overlapping face pair is separated by more than the tolerance
    (`isolated t=1e-3`, `pairs<tol = 0` in #4516 `logs/criterion.txt`), the patched renderer must
    produce the SAME picture as the shipped one. This is the control that would catch a fix which
    "improves" things by reordering every cut everywhere.

Step 4: writes the converged SVG for both delivered scenes into `out/` and reports per-part pixel
    movement. Published `art/` bytes are opened read-only and never written.

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_final.py
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402
from measure_fix2 import svg_fixed  # noqa: E402
from measure_gate import gate  # noqa: E402

OUT = HERE / "out"


def clean_scenes():
    """Scenes with NO overlapping face pair below 2e-7, under the GLOBAL gate form.

    Built here so the control cannot be satisfied by a corpus that has no clean member.
    Each is two through three separated boxes on a tilted camera: every overlapping pair is
    either parallel-and-separated, or crossing but far from the tolerance.
    """
    out = []
    for tilt in (0.0, 20.0):
        for gap in (40.0, 80.0, 160.0):
            out.append((f"twobox gap={gap:g} tilt={tilt:g}", _two_box(gap, tilt)))
    return out


def _two_box(gap, tilt):
    import yaml as _yaml

    spec = {
        "frame": [320, 240],
        "background": "#f2eee5",
        "camera": {"origin": [160, 120], "scale": 2.0, "yaw": 18, "pitch": 24},
        "parts": {},
    }
    # Separation must exceed the box size along the view's depth gradient; an offset smaller
    # than the box makes the two solids interpenetrate and their planes nearly identical,
    # which is what made the first version of this control report 20 below-tolerance pairs
    # for boxes it claimed were 5 units apart. Size 20, separation 40/80/160.
    for name, z, fill in (("front", 40.0, "#8a5a2c"), ("back", 40.0 - gap, "#5d6b72")):
        spec["parts"][name] = {"boxes": {"body": {"at": [0, 0, z],
                                              "size": [20, 18, 20],
                                              "fill": fill,
                                              "turn": tilt}}}
    return _yaml.safe_load(_yaml.safe_dump(spec))


def part_masks(svg):
    from PIL import Image, ImageDraw
    width = int(N.PATH_RE.findall(svg)[0] and
                __import__("re").search(r'width="(\d+)"', svg).group(1))
    height = int(__import__("re").search(r'height="(\d+)"', svg).group(1))
    out = {}
    for tag, _fill, d in N.PATH_RE.findall(svg):
        img = Image.new("1", (width, height), 0)
        dr = ImageDraw.Draw(img)
        for poly in N._subpaths(d):
            dr.polygon(poly, fill=1)
        out.setdefault(tag, []).append(img)
    masks = {}
    for tag, imgs in out.items():
        stacked = None
        for img in imgs:
            arr = N.np.asarray(img, dtype=bool) if hasattr(N, "np") else None
        masks[tag] = imgs
    return masks, (width, height)


def main():
    print(f"{'=' * 76}\nP5: gate before vs after the patch (this slice edits nothing in scripts/)\n{'=' * 76}")
    for label, path in (("shipped", N.SHIPPED), ("candidate", N.CANDIDATE)):
        ok, below, worst, gap = gate(N.load(path))
        print(f"  {label:10s} gate={'GREEN' if ok else 'RED'}  pairs<2e-7: {below}  worst {worst}")
    print("  EXPECTED: 134 and 107, RED both times -- unchanged from the pre-patch run.")

    print(f"\n{'=' * 76}\nN3: a scene with no near-depth pair must be untouched\n{'=' * 76}")
    print("  NOTE (my prereg was wrong here): PREREGISTRATION N3 named `isolated t=1e-3` citing\n"
          "  'pairs<tol = 0', but that 0 is the CROSS-PART column of #4516 logs/criterion.txt;\n"
          "  the GLOBAL column -- the form I adopted as the gate -- reads 68 for every isolated\n"
          "  variant. No scene in the committed corpus is clean under the global form. N3 is\n"
          "  therefore run on scenes built here instead, and the original wording is recorded\n"
          "  as unsatisfiable rather than quietly replaced.")
    sys.path.insert(0, str(N.REPO / ".scratch/4503-gauge-boundary"))
    import gauge  # noqa: E402
    clean = 0
    all_scenes = clean_scenes()
    for name, spec in all_scenes:
        pairs = gauge.face_pairs(spec, cross_part_only=False)
        below = sum(1 for _ta, _tb, lo, _hi, _a in pairs if lo <= 2e-7)
        a = N.picture_rgb(N.svg_shipped(spec))
        b = N.picture_rgb(svg_fixed(spec))
        d = N.diff_px(a, b)
        ok = below == 0 and d == 0
        clean += 1 if ok else 0
        print(f"  {name:26s} overlapping pairs={len(pairs):3d} below tol={below:3d}  "
              f"patched-vs-shipped: {d} px  {'PASS' if ok else 'FAIL'}")
    n3_ok = clean == len(all_scenes)
    print(f"  N3 {'PASS' if n3_ok else 'FAIL'}: "
          f"{clean}/{len(all_scenes)} clean scenes are bit-identical")

    print(f"\n{'=' * 76}\nStep 4: converged output, per-part movement\n{'=' * 76}")
    OUT.mkdir(exist_ok=True)
    for label, path in (("keeper", N.SHIPPED), ("keeper2", N.CANDIDATE)):
        spec = N.load(path)
        shipped_svg = N.svg_shipped(spec)
        fixed_svg = svg_fixed(spec)
        target = OUT / f"{label}.order-free.svg"
        target.write_text(fixed_svg, encoding="utf-8")
        a = N.picture_rgb(shipped_svg)
        b = N.picture_rgb(fixed_svg)
        diff = (a != b).any(axis=2)
        moved = {}
        for tag, _f, d in N.PATH_RE.findall(fixed_svg):
            from PIL import Image, ImageDraw
            img = Image.new("1", (a.shape[1], a.shape[0]), 0)
            dr = ImageDraw.Draw(img)
            for poly in N._subpaths(d):
                dr.polygon(poly, fill=1)
            m = N.np.asarray(img, dtype=bool)
            n = int((diff & m).sum())
            if n:
                moved[tag] = moved.get(tag, 0) + n
        print(f"\n  {label}: wrote {target.relative_to(N.REPO)} "
              f"({len(fixed_svg)} bytes), total moved {int(diff.sum())} px")
        for tag, n in sorted(moved.items(), key=lambda kv: -kv[1]):
            print(f"    {tag:18s} {n:5d} px")
        if not moved:
            print("    none")
    print("\npublished art/ unchanged: out/ is a new directory, nothing under .scratch/4444-keeper "
          "or .scratch/4482-cotter-front was opened for writing.")
    # N3 failing is this slice's designed result: the fix is a full-scene resampling. Report it
    # in the exit code as well as the text, so a reader cannot miss it by reading only the status.
    code = 0 if n3_ok else 1
    print(f"\nEXIT={code}")
    print(N.STEP_COMPLETE.format(name="measure_final", code=code))
    return code


if __name__ == "__main__":
    sys.exit(main())
