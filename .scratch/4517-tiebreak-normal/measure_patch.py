"""Steps 2-4: does a canonical-rank tie-break collapse the 10 key orders to one picture?

Per the pre-registration (P1-P5, N1-N3). Everything is measured at 1x in two units:

  mask -- silhouette union, the unit #4482 / #4516 class counts were taken in
  rgb  -- per-pixel colour, which also catches "different part won the same pixels"

usage: .venv/bin/python .scratch/4517-tiebreak-normal/measure_patch.py
exit 1 iff a pre-registered negative control failed (that is the only hard failure here);
pre-registered prediction failures are printed as FAIL-<NAME> and also exit 1.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import normalize as N  # noqa: E402

BG_TOL = 2e-5   # P2 band width in depth units
REPORT = []
# Printed only if main() reaches its end. measure_all.py uses it to tell a designed red
# (this step ran, its verdict is fail) from a step that crashed before deciding anything.
STEP_COMPLETE = N.STEP_COMPLETE


def say(line=""):
    print(line)
    REPORT.append(line)


def pictures(spec, render):
    out = []
    for name, variant in N.variants(spec):
        svg = render(variant)
        out.append((name, N.picture_mask(svg), N.picture_rgb(svg)))
    return out


def class_report(label, pics):
    by_mask = N.classes([(n, m) for n, m, _c in pics])
    by_rgb = N.classes([(n, c) for n, _m, c in pics])
    say(f"  {label:9s} mask classes={len(by_mask)}  rgb classes={len(by_rgb)}")
    if len(by_mask) > 1:
        base = dict((n, m) for n, m, _c in pics)["file order"]
        for rep in by_mask:
            member = rep[0][0]
            d = N.diff_px(base, dict((n, m) for n, m, _c in pics)[member])
            say(f"      [{len(rep):2d} orders] e.g. {member:22s} vs file order: {d} px")
    return len(by_mask), len(by_rgb)


def per_part(spec, a, b_svg):
    """Which data-part tags' pixels differ between two pictures (rgb unit).

    `a` is an rgb picture, `b_svg` the other rendering. The pictures are compared as rgb
    (not mask) so a pixel that changed hands between two parts is attributed, not just
    "something moved".
    """
    b = N.picture_rgb(b_svg)
    tags = {}
    for tag, _fill, d in N.PATH_RE.findall(b_svg):
        from PIL import Image, ImageDraw
        img = Image.new("1", (a.shape[1], a.shape[0]), 0)
        dr = ImageDraw.Draw(img)
        for poly in N._subpaths(d):
            dr.polygon(poly, fill=1)
        tags[tag] = np.asarray(img, dtype=bool)
    diff = (a != b).any(axis=2)
    return {t: int((diff & m).sum()) for t, m in tags.items() if int((diff & m).sum())}


def band_mask(spec, mag=BG_TOL):
    """Pixels where some pair of faces differs in depth by less than `mag` and both cover them."""
    width, height, _bg, faces = N.assemble.scene(N.copy.deepcopy(spec))
    mask = np.zeros((height, width), dtype=bool)
    prep = []
    for tri, _fill, _tag in faces:
        plane = N.vv.depth_plane(tri)
        if plane is not None:
            prep.append((tri, plane, N.vv.bbox(tri)))
    for i, (tri_a, plane_a, box_a) in enumerate(prep):
        for tri_b, plane_b, box_b in prep[i + 1:]:
            if not N.vv.overlaps(box_a, box_b):
                continue
            x0 = max(0, int(min(box_a[0], box_b[0])) - 1)
            x1 = min(width, int(max(box_a[2], box_b[2])) + 2)
            y0 = max(0, int(min(box_a[1], box_b[1])) - 1)
            y1 = min(height, int(max(box_a[3], box_b[3])) + 2)
            if x1 <= x0 or y1 <= y0:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
            inside = _inside(tri_a, gx, gy) & _inside(tri_b, gx, gy)
            if not inside.any():
                continue
            d = (_plane(plane_a, gx, gy) - _plane(plane_b, gx, gy))[inside]
            hit = np.abs(d) < mag
            if hit.any():
                block = mask[y0:y1, x0:x1]
                block[np.argwhere(inside)[hit][:, 0], np.argwhere(inside)[hit][:, 1]] = True
    return mask


def _plane(p, gx, gy):
    return p[0] * gx + p[1] * gy + p[2]


def _inside(tri, gx, gy):
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(tri, tri[1:] + tri[:1]))
    sign = 1.0 if area >= 0 else -1.0
    ok = np.ones(gx.shape, dtype=bool)
    for a, b in zip(tri, tri[1:] + tri[:1]):
        ok &= sign * ((b[0] - a[0]) * (gy - a[1]) - (b[1] - a[1]) * (gx - a[0])) >= 0
    return ok


def main():
    failures = []
    for label, path in (("shipped", N.SHIPPED), ("candidate", N.CANDIDATE)):
        spec = N.load(path)
        say(f"\n{'=' * 78}\n{label}: {Path(path).name}\n{'=' * 78}")

        # --- N1: the instrument must still see the disease on the untouched renderer
        base_pics = pictures(spec, N.svg_shipped)
        n_mask, n_rgb = class_report("shipped", base_pics)
        say(f"  N1 {'RED as predicted' if n_mask > 1 else 'GREEN -> INSTRUMENT BLIND'}"
            f"  (mask classes {n_mask} > 1 expected)")
        if n_mask <= 1:
            failures.append(f"N1 {label}")

        # --- patch
        patched = pictures(spec, N.svg_canonical)
        p_mask, p_rgb = class_report("canonical", patched)
        say(f"  P1 {'PASS' if p_mask == 1 and p_rgb == 1 else 'FAIL-SECOND-CARRIER'}"
            f"  (mask={p_mask}, rgb={p_rgb}, both must be exactly 1)")
        if not (p_mask == 1 and p_rgb == 1):
            failures.append(f"P1 {label}")

        # --- N2: put the index back, only that one line, and the disease must return
        faces = N.faces_of(spec)
        rank = list(range(len(faces)))  # = enumeration order, i.e. the shipped rule
        groups = {}
        width, height, background, _f = N.assemble.scene(N.copy.deepcopy(spec))
        for poly, color, comp in N.fragments_canonical(faces, 1e-5, rank=rank):
            groups.setdefault((comp, color), []).append(poly)
        n2_svg = N._svg(width, height, background, groups)
        n2_mask = N.picture_mask(n2_svg)
        n2_base = N.picture_mask(N.svg_shipped(spec))
        say(f"  N2 {'RED as predicted' if N.diff_px(n2_mask, n2_base) == 0 else 'MISMATCH'}"
            f"  (rank=index reproduces the shipped picture: {N.diff_px(n2_mask, n2_base)} px diff)")
        if N.diff_px(n2_mask, n2_base) != 0:
            failures.append(f"N2 {label}")

        # --- P2 / P3 / P4 against the independent judge
        shipped_rgb = N.picture_rgb(N.svg_shipped(spec))
        canon_rgb = N.picture_rgb(N.svg_canonical(spec))
        ref = N.reference_picture(spec)
        p2 = N.diff_px(shipped_rgb, canon_rgb)
        band = band_mask(spec)
        off_band = int((((shipped_rgb != canon_rgb).any(axis=2)) & ~band).sum())
        say(f"  P2 shipped->canonical: {p2} px differ, {off_band} of them OUTSIDE the "
            f"|d|<{BG_TOL:g} band  {'PASS' if p2 <= 120 and off_band == 0 else 'FAIL-LOCALITY'}")
        if not (p2 <= 120 and off_band == 0):
            failures.append(f"P2 {label}")

        ref_bg = np.array([int(background[i:i + 2], 16) for i in (1, 3, 5)], dtype=np.uint8)
        ref_mask = (ref != ref_bg).any(axis=2)
        d_ship_ref = N.diff_px((shipped_rgb != ref_bg).any(axis=2), ref_mask)
        d_canon_ref = N.diff_px((canon_rgb != ref_bg).any(axis=2), ref_mask)
        say(f"  P3 vs independent judge R: shipped {d_ship_ref} px, canonical {d_canon_ref} px "
            f"{'PASS' if d_canon_ref <= d_ship_ref and d_canon_ref <= 40 else 'FAIL-TRUTH'}")
        if not (d_canon_ref <= d_ship_ref and d_canon_ref <= 40):
            failures.append(f"P3 {label}")

        # --- P4: background showing through where a face actually covers the pixel
        covered = np.zeros(ref_mask.shape, dtype=bool)
        for tri, _fill, _tag in faces:
            if N.vv.depth_plane(tri) is None:
                continue
            gx, gy = np.meshgrid(np.arange(covered.shape[1]) + 0.5,
                                 np.arange(covered.shape[0]) + 0.5)
            covered |= _inside(tri, gx, gy)
        hole_ship = int((covered & (shipped_rgb == ref_bg).all(axis=2)).sum())
        hole_canon = int((covered & (canon_rgb == ref_bg).all(axis=2)).sum())
        say(f"  P4 background inside covered area: shipped {hole_ship} px, "
            f"canonical {hole_canon} px  (read-only, no threshold)")

        # --- per-part movement
        moved = per_part(spec, shipped_rgb, N.svg_canonical(spec))
        say(f"  step 4 per-part pixels moved: "
            + (", ".join(f"{k}={v}" for k, v in sorted(moved.items(), key=lambda kv: -kv[1]))
               or "none"))

    say(f"\nCONTROLS/PREDICTIONS FAILED: {failures or 'none'}")
    say(f"EXIT={1 if failures else 0}")
    print(STEP_COMPLETE.format(name="measure_patch", code=1 if failures else 0))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
