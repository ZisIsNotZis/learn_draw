"""Shared instrument for the key-order-invariance boundary sweep (zero browser).

Nothing here edits the repository. It reads the two committed studies, offsets boxes in
memory, and measures at the SVG layer.

Units, chosen so the numbers are comparable to `#4482` RESULT.md section 8:

  picture  -- every part's subpaths unioned, rasterised at 1x, compared by XOR count.
              Subpaths of one part overlap (one compound path per component+colour), so
              summing subpath areas would double-count; this unions instead.
  area     -- the same union rasterised at 4x and divided by 16, matching the area column
              of the section 8.1/8.2 tables.

A 1x rasteriser resolves nothing below one pixel, which is exactly the point of the
readability budget: it is the same question a reader looking at the delivered PNG asks.
"""
import copy
import re
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import assemble  # noqa: E402
import vector_visibility as vv  # noqa: E402

SHIPPED = REPO / ".scratch/4444-keeper/art/keeper.yaml"
CANDIDATE = HERE.parent / "4482-cotter-front/art/keeper2.yaml"
W, H = 720, 400
SS_AREA = 4
# compile_svg emits: <path id="face-N" data-part="TAG" fill="#hex" d="M ..."/>
PATH_RE = re.compile(r'data-part="([^"]+)" fill="[^"]*" d="([^"]+)"')


def load(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def part_of(tag):
    """Face tag 'cotter.blade' -> part name 'cotter'."""
    return tag.split(".")[0]


def faces(spec):
    return assemble.scene(copy.deepcopy(spec))[3]


# ---------------------------------------------------------------- geometry (no raster)


def depth_gradient(spec):
    """d(view depth)/d(world): depth units per model unit along each axis.

    assemble.scene().camera_project: depth = forward*cb + z*sb, forward = -x*sa + y*ca.
    Its norm is camera.scale, since the projection is orthographic and scale-only.
    """
    import math
    cam = spec["camera"]
    yaw = math.radians(cam.get("yaw", 25))
    pitch = math.radians(cam.get("pitch", 28))
    scale = cam["scale"]
    return (-scale * math.sin(yaw) * math.cos(pitch),
            scale * math.cos(yaw) * math.cos(pitch),
            scale * math.sin(pitch))


def depth_at(plane, x, y):
    return plane[0] * x + plane[1] * y + plane[2]


def _poly_area(poly):
    return abs(sum(a[0] * b[1] - b[0] * a[1]
                   for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


def overlap_poly(tri_a, tri_b):
    """Screen-space intersection polygon of two projected triangles."""
    poly = [(p[0], p[1]) for p in tri_a]
    for k in range(3):
        b0, b1 = tri_b[k], tri_b[(k + 1) % 3]
        if len(poly) < 3:
            return []
        out = []
        for p, q in zip(poly, poly[1:] + poly[:1]):
            fp = (b1[0] - b0[0]) * (p[1] - b0[1]) - (b1[1] - b0[1]) * (p[0] - b0[0])
            fq = (b1[0] - b0[0]) * (q[1] - b0[1]) - (b1[1] - b0[1]) * (q[0] - b0[0])
            if fp >= 0:
                out.append(p)
            if (fp >= 0) != (fq >= 0):
                t = fp / (fp - fq)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        poly = out
    return poly if len(poly) >= 3 else []


def overlap_area_px(tri_a, tri_b):
    poly = overlap_poly(tri_a, tri_b)
    return _poly_area(poly) if poly else 0.0


def gap_over_overlap(tri_a, plane_a, tri_b, plane_b):
    """(min, max) of |depth(a) - depth(b)| over the projected overlap.

    Min is what a tie-break can bite on: where the two planes cross, the gap is zero
    regardless of any box offset, so the honest question is how much of the overlap is
    within the bias window, not whether one sample point looks separated.
    """
    poly = overlap_poly(tri_a, tri_b)
    if not poly:
        return 0.0, 0.0
    # The gap d(p) = depth_a - depth_b is LINEAR over screen space, so its exact minimum
    # over the convex overlap is at a vertex -- UNLESS it changes sign, in which case the
    # zero line crosses the overlap and the true minimum is exactly 0. Vertex sampling
    # alone would miss that, and reporting a positive minimum for a crossing pair is the
    # difference between a working criterion and a wrong one.
    vals = [depth_at(plane_a, x, y) - depth_at(plane_b, x, y)
            for x, y in ((p[0], p[1]) for p in poly)]
    if min(vals) <= 0.0 <= max(vals):
        return 0.0, max(abs(v) for v in vals)
    return min(abs(v) for v in vals), max(abs(v) for v in vals)


def face_pairs(spec, min_area=1.0, cross_part_only=True):
    """Overlapping face pairs: (tag_a, tag_b, gap_min, gap_max, area_px).

    `cross_part_only=False` also returns pairs from the same part. That matters: the
    renderer's tie-break in visible_fragments() is GLOBAL -- it iterates every face
    against every other face and never compares component names -- so two nested boxes
    inside one part are just as capable of carrying an index-dependent winner as two
    separate parts. Filtering them out of a criterion silently loses that carrier.
    """
    prep = []
    for tri, _color, tag in faces(spec):
        plane = vv.depth_plane(tri)
        if plane is not None:
            prep.append((tri, plane, tag, vv.bbox(tri)))
    out = []
    for i, (tri_a, plane_a, tag_a, box_a) in enumerate(prep):
        for tri_b, plane_b, tag_b, box_b in prep[i + 1:]:
            if cross_part_only and part_of(tag_a) == part_of(tag_b):
                continue
            if not vv.overlaps(box_a, box_b):
                continue
            if not vv._positive_area_overlap(tri_a, tri_b):
                continue
            area = overlap_area_px(tri_a, tri_b)
            if area < min_area:
                continue
            lo, hi = gap_over_overlap(tri_a, plane_a, tri_b, plane_b)
            out.append((tag_a, tag_b, lo, hi, area))
    return out


def coplanar_tally(spec, tol=1e-9, uniform=True):
    """Which parts are in coplanar contact with another part, and on how much area.

    Two distinct degeneracies show up between projected faces of different parts:

      uniform  -- the two planes are the SAME plane (gap_max ~ 0). The whole overlap is
                  inside any bias window, so the winner is pure index order everywhere.
      crossing -- the planes intersect in a line inside the overlap (gap_min ~ 0,
                  gap_max large). Only a band around that line is inside the window, so
                  the winner flips along a stripe rather than over a face.

    `uniform=True` counts only the first; `uniform=False` counts anything whose minimum
    falls inside the window, i.e. crossing pairs too. Both are reported; the
    pre-registered selection rule runs on the uniform tally, falling back to contact.
    """
    tally, areas = {}, {}
    for tag_a, tag_b, lo, hi, area in face_pairs(spec):
        if (hi if uniform else lo) > tol:
            continue
        for tag in (tag_a, tag_b):
            p = part_of(tag)
            tally[p] = tally.get(p, 0) + 1
            areas[p] = max(areas.get(p, 0.0), area)
    return tally, areas


def moved_part(spec, tol=1e-9):
    """Pre-registration section 3: most coplanar mentions; then fewer boxes; then name."""
    tally, _ = coplanar_tally(spec, tol, uniform=True)
    if not tally:
        tally, _ = coplanar_tally(spec, tol, uniform=False)
    if not tally:
        return None, tally
    ranked = sorted(tally.items(),
                    key=lambda kv: (-kv[1], len(spec["parts"][kv[0]]["boxes"]), kv[0]))
    return ranked[0][0], tally


def offset(spec, part, dz):
    out = copy.deepcopy(spec)
    for box in out["parts"][part]["boxes"].values():
        at = list(box.get("at", [0, 0, 0]))
        at[2] = at[2] + dz
        box["at"] = at
    return out


# ------------------------------------------------------------------ raster (SVG layer)


def tag_polys(spec):
    """data-part tag ('cotter.blade') -> its subpaths. Keys match #4482's table columns."""
    svg = assemble.compile_svg(copy.deepcopy(spec))
    out = {}
    for tag, d in PATH_RE.findall(svg):
        polys = []
        for sub in d.split("M ")[1:]:
            pts = []
            for tok in re.split(r"[LZ] ?", sub):
                tok = tok.strip()
                if not tok:
                    continue
                x, y = tok.split()[:2]
                pts.append((float(x), float(y)))
            if len(pts) >= 3:
                polys.append(pts)
        out.setdefault(tag, []).extend(polys)
    return out


def part_polys(spec):
    """part name -> every subpath of every box in that part."""
    by = {}
    for tag, polys in tag_polys(spec).items():
        by.setdefault(part_of(tag), []).extend(polys)
    return by


def _raster(polys, ss):
    img = Image.new("1", (W * ss, H * ss), 0)
    dr = ImageDraw.Draw(img)
    for p in polys:
        dr.polygon([(x * ss, y * ss) for x, y in p], fill=1)
    return np.asarray(img, dtype=bool)


# ------------------------------------------------------- N1 control (bias as a knob)


def fragments_with(faces, bias_mag):
    """Verbatim copy of vv.visible_fragments with `bias` as a parameter.

    scripts/vector_visibility.py is NOT edited. If this copy drifts from it, N1 no longer
    says anything about the shipped renderer -- which is why it is copied, not imported.
    """
    prepared = []
    for tri, color, component in faces:
        plane = vv.depth_plane(tri)
        if plane is not None:
            prepared.append((tri, color, component, plane, vv.bbox(tri)))
    for index, (tri, color, component, plane, box) in enumerate(prepared):
        fragments = [list(tri)]
        for other_index, (other, _, _, other_plane, other_box) in enumerate(prepared):
            if (other_index == index or not vv.overlaps(box, other_box)
                    or not vv._positive_area_overlap(tri, other)):
                continue
            da = other_plane[0] - plane[0]
            db = other_plane[1] - plane[1]
            dc = other_plane[2] - plane[2]
            bias = bias_mag if other_index < index else -bias_mag
            cutter = vv.line_clip(list(other),
                                  lambda p: da * p[0] + db * p[1] + dc + bias, True)
            if len(cutter) < 3:
                continue
            nxt = []
            cut_box = vv.bbox(cutter)
            for frag in fragments:
                if vv.overlaps(vv.bbox(frag), cut_box):
                    nxt.extend(vv.subtract_convex(frag, cutter))
                else:
                    nxt.append(frag)
            fragments = nxt
            if not fragments:
                break
        for frag in fragments:
            yield frag, color, component


def svg_with(spec, bias_mag):
    """Same element format compile_svg emits, so picture_from_svg() reads it."""
    width, height, _bg, faces = assemble.scene(copy.deepcopy(spec))
    groups = {}
    for polygon, color, component in fragments_with(faces, bias_mag):
        groups.setdefault((component, color), []).append(polygon)
    rows = [f'<svg width="{width}" height="{height}">']
    for i, ((component, color), polygons) in enumerate(groups.items()):
        path = vv._compound_path(polygons)
        if path:
            rows.append(f'<path id="face-{i}" data-part="{component}" '
                        f'fill="{color}" d="{path}"/>')
    rows.append("</svg>")
    return "\n".join(rows)


def picture_from_svg(svg):
    """1x union mask of every data-part path in an SVG string."""
    polys = []
    for _tag, d in PATH_RE.findall(svg):
        for sub in d.split("M ")[1:]:
            pts = []
            for tok in re.split(r"[LZ] ?", sub):
                tok = tok.strip()
                if not tok:
                    continue
                x, y = tok.split()[:2]
                pts.append((float(x), float(y)))
            if len(pts) >= 3:
                polys.append(pts)
    return _raster(polys, 1)


def picture(spec):
    """1x union mask of the whole scene."""
    by = part_polys(spec)
    return _raster([p for polys in by.values() for p in polys], 1)


# ------------------------------------------------------- key orders (10, per PREREG S2)

def reorder(spec, part_order=None, box_order=None):
    out = copy.deepcopy(spec)
    parts = out["parts"]
    if part_order:
        out["parts"] = {k: parts[k] for k in part_order}
    if box_order:
        for name, order in box_order.items():
            boxes = out["parts"][name]["boxes"]
            out["parts"][name]["boxes"] = {k: boxes[k] for k in order}
    return out


def variants(spec):
    """The same 10 legal key orders as #4482 measure_order.py, so tables align row for row."""
    parts = list(spec["parts"])
    boxes = {n: list(p["boxes"]) for n, p in spec["parts"].items()}
    yield "file order", copy.deepcopy(spec)
    yield "parts alpha", reorder(spec, sorted(parts))
    yield "parts reverse", reorder(spec, sorted(parts, reverse=True))
    yield "boxes alpha", reorder(spec, None, {n: sorted(b) for n, b in boxes.items()})
    yield "boxes reverse", reorder(spec, None, {n: sorted(b, reverse=True) for n, b in boxes.items()})
    zt = sorted(parts, key=lambda n: min(b.get("at", [0, 0, 0])[2]
                                        for b in spec["parts"][n]["boxes"].values()))
    yield "parts z-layered", reorder(spec, zt)
    yield "all alpha", reorder(spec, sorted(parts), {n: sorted(b) for n, b in boxes.items()})
    yield "all reverse", reorder(spec, sorted(parts, reverse=True),
                                 {n: sorted(b, reverse=True) for n, b in boxes.items()})
    if "cotter" in boxes:
        b = boxes["cotter"]
        yield "cotter reversed", reorder(spec, None, {"cotter": list(reversed(b))})
        yield "legs before blade", reorder(
            spec, None, {"cotter": [x for x in b if x != "blade"] + ["blade"]})


def tag_area(spec, tag):
    """4x union area of one data-part tag, divided by 16 -- the section 8.1/8.2 unit."""
    return int(_raster(tag_polys(spec).get(tag, []), SS_AREA).sum()) // (SS_AREA * SS_AREA)


def classes(specs):
    """[(name, spec)] -> (classes as [(rep_mask, [names])], {name: delta px vs first})."""
    reps = []
    for name, spec in specs:
        m = picture(spec)
        for rep, members in reps:
            if int((m ^ rep).sum()) == 0:
                members.append(name)
                break
        else:
            reps.append((m, [name]))
    ref = picture(specs[0][1])
    deltas = {name: int((ref ^ picture(spec)).sum()) for name, spec in specs}
    return reps, deltas
