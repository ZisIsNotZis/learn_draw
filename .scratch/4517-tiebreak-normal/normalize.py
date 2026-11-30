"""Canonical-key tie-break (shape B from PREREGISTRATION section 2) and an independent judge.

`scripts/vector_visibility.py` is NOT edited. `fragments_canonical` below is a copy of
`visible_fragments()` with exactly ONE line changed: the bias sign is decided by a rank
computed from geometry and colour instead of by the enumeration index. `EPS`, `line_clip`,
`subtract_convex`, `_compound_path` are the repository's own functions, imported.

The independent judge `reference_picture()` shares nothing with that code path: no clipping,
no EPS band, no bias. At every pixel centre it takes the argmax of the faces' own depth
planes. Where the SVG pipeline can disagree with itself about the band around a depth-crossing
line, the reference still has a definite answer, which is what makes it a judge.

Zero browser, zero GPU, numpy only.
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
CANDIDATE = REPO / ".scratch/4482-cotter-front/art/keeper2.yaml"
PATH_RE = re.compile(r'data-part="([^"]+)" fill="([^"]*)" d="([^"]+)"')

# Every measurement script prints this as its last line iff main() ran to completion.
# measure_all.py classifies a step by (sentinel present, exit code): a step that raises
# prints no sentinel, so it is reported as DID-NOT-RUN and never counted as "expected red".
STEP_COMPLETE = "@@STEP-COMPLETE@@ {name} exit={code}"
SIG = 12  # significant digits used in the canonical key, per the pre-registration


def load(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def faces_of(spec):
    return assemble.scene(copy.deepcopy(spec))[3]


# ------------------------------------------------------------------ canonical key


def _round(v):
    """Round to SIG significant digits; +0.0 collapses -0.0 so the key cannot flip on a sign."""
    return float(f"{v:.{SIG}g}") + 0.0


def _canonical_tri(tri):
    pts = sorted((_round(p[0]), _round(p[1]), _round(p[2])) for p in tri)
    return tuple(pts)


def canonical_key(face):
    """(component, color, plane, vertices) -- every term is independent of input order."""
    tri, color, component = face
    plane = vv.depth_plane(tri)
    plane_key = tuple(_round(v) for v in plane) if plane is not None else (0.0, 0.0, 0.0)
    return (component, color, plane_key, _canonical_tri(tri))


def ranks(faces):
    """Rank of each face in canonical order. Duplicate keys are a hard error, not a guess."""
    keys = [canonical_key(f) for f in faces]
    if len(set(keys)) != len(keys):
        dup = len(keys) - len(set(keys))
        raise RuntimeError(f"FAIL-CANONICAL: {dup} faces share a canonical key; "
                           "the order would still be decided by enumeration")
    order = sorted(range(len(keys)), key=lambda i: keys[i])
    rank = [0] * len(faces)
    for position, index in enumerate(order):
        rank[index] = position
    return rank


# ------------------------------------------------------------------ patched renderer


def fragments_canonical(faces, bias_mag=1e-5, rank=None):
    """`vv.visible_fragments` with `bias` decided by canonical rank instead of index."""
    if rank is None:
        rank = ranks(faces)
    prepared = []
    for index, (tri, color, component) in enumerate(faces):
        plane = vv.depth_plane(tri)
        if plane is not None:
            prepared.append((index, tri, color, component, plane, vv.bbox(tri)))
    for index, tri, color, component, plane, box in prepared:
        fragments = [list(tri)]
        for other_index, other, _, _, other_plane, other_box in prepared:
            if (other_index == index or not vv.overlaps(box, other_box)
                    or not vv._positive_area_overlap(tri, other)):
                continue
            da = other_plane[0] - plane[0]
            db = other_plane[1] - plane[1]
            dc = other_plane[2] - plane[2]
            # THE ONE CHANGED LINE: rank instead of enumeration index.
            bias = bias_mag if rank[other_index] < rank[index] else -bias_mag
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


def _svg(width, height, background, groups, id_prefix=""):
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}">', '<!-- background: canvas ground -->',
            f'<rect id="{id_prefix}background" width="{width}" height="{height}" '
            f'fill="{background}"/>']
    for i, ((component, color), polygons) in enumerate(groups.items()):
        path = vv._compound_path(polygons)
        if path:
            rows.append(f'<path id="{id_prefix}face-{i}" data-part="{component}" '
                        f'fill="{color}" d="{path}"/>')
    return "\n".join(rows + ["</svg>", ""])


def svg_canonical(spec, bias_mag=1e-5):
    """Same element format `assemble.compile_svg` emits, so the readers below apply to both."""
    width, height, background, faces = assemble.scene(copy.deepcopy(spec))
    groups = {}
    for polygon, color, component in fragments_canonical(faces, bias_mag):
        groups.setdefault((component, color), []).append(polygon)
    return _svg(width, height, background, groups)


def svg_shipped(spec):
    """Baseline: the repository renderer, called and never copied."""
    return assemble.compile_svg(copy.deepcopy(spec))


def variants(spec):
    """The 10 legal key orders, taken from the committed #4516 instrument (gauge.variants)."""
    sys.path.insert(0, str(REPO / ".scratch/4503-gauge-boundary"))
    import gauge  # noqa: E402  (committed instrument, not a copy)
    return gauge.variants(spec)


# ------------------------------------------------------------------ picture readers


def _subpaths(d):
    out = []
    for sub in d.split("M ")[1:]:
        pts = []
        for tok in re.split(r"[LZ] ?", sub):
            tok = tok.strip()
            if not tok:
                continue
            x, y = tok.split()[:2]
            pts.append((float(x), float(y)))
        if len(pts) >= 3:
            out.append(pts)
    return out


def picture_rgb(svg):
    """Per-pixel colour rasterisation, 1x. Distinguishes "who won", not just the silhouette."""
    m = re.search(r'<rect[^>]*width="(\d+)" height="(\d+)" fill="([^"]+)"', svg)
    w, h, bg = int(m.group(1)), int(m.group(2)), m.group(3)
    img = Image.new("RGB", (w, h), bg)
    dr = ImageDraw.Draw(img)
    for _tag, fill, d in PATH_RE.findall(svg):
        for poly in _subpaths(d):
            dr.polygon(poly, fill=fill)
    return np.asarray(img, dtype=np.uint8)


def picture_mask(svg):
    """Silhouette only -- the unit the published `#4482`/`#4516` class counts were taken in."""
    m = re.search(r'<rect[^>]*width="(\d+)" height="(\d+)"', svg)
    w, h = int(m.group(1)), int(m.group(2))
    img = Image.new("1", (w, h), 0)
    dr = ImageDraw.Draw(img)
    for _tag, _fill, d in PATH_RE.findall(svg):
        for poly in _subpaths(d):
            dr.polygon(poly, fill=1)
    return np.asarray(img, dtype=bool)


def diff_px(a, b):
    if a.ndim == 3:
        return int((a != b).any(axis=2).sum())
    return int((a ^ b).sum())


def classes(pictures):
    """Greedy equivalence classes by exact pixel equality."""
    reps = []
    for name, pic in pictures:
        for rep in reps:
            if diff_px(pic, rep[1]) == 0:
                rep[0].append(name)
                break
        else:
            reps.append([[name], pic])
    return reps


# ------------------------------------------------------------------ independent judge R


def reference_picture(spec, ss=1):
    """Colour of the frontmost face at each pixel centre. No clipping, no EPS, no bias.

    Depth is compared with the face's own plane; ties (|d| below float noise) are broken by
    canonical key, which is order-free by construction. Every face is drawn only inside its
    projected bounding box, so the loop stays cheap at 1x.
    """
    width, height, background, faces = assemble.scene(copy.deepcopy(spec))
    w, h = width * ss, height * ss
    bg = tuple(int(background[i:i + 2], 16) for i in (1, 3, 5))
    best = np.full((h, w), -np.inf)
    colour = np.zeros((h, w, 3), dtype=np.uint8)
    colour[:, :] = bg
    keys = [canonical_key(f) for f in faces]
    order = sorted(range(len(faces)), key=lambda i: keys[i])  # draw far->near among ties
    for index in order:
        tri, fill, _component = faces[index]
        plane = vv.depth_plane(tri)
        if plane is None:
            continue
        xs = [p[0] for p in tri]
        ys = [p[1] for p in tri]
        x0 = max(0, int(np.floor(min(xs) * ss)) - 1)
        x1 = min(w, int(np.ceil(max(xs) * ss)) + 1)
        y0 = max(0, int(np.floor(min(ys) * ss)) - 1)
        y1 = min(h, int(np.ceil(max(ys) * ss)) + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        px = (np.arange(x0, x1) + 0.5) / ss
        py = (np.arange(y0, y1) + 0.5) / ss
        gx, gy = np.meshgrid(px, py)
        inside = np.ones(gx.shape, dtype=bool)
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(tri, tri[1:] + tri[:1]))
        sign = 1.0 if area >= 0 else -1.0
        for a, b in zip(tri, tri[1:] + tri[:1]):
            side = sign * ((b[0] - a[0]) * (gy - a[1]) - (b[1] - a[1]) * (gx - a[0]))
            inside &= side >= 0
            if not inside.any():
                break
        if not inside.any():
            continue
        depth = plane[0] * gx + plane[1] * gy + plane[2]
        sub_best = best[y0:y1, x0:x1]
        win = inside & (depth > sub_best)
        if not win.any():
            continue
        sub_best[win] = depth[win]
        rgb = tuple(int(fill[i:i + 2], 16) for i in (1, 3, 5))
        sub_colour = colour[y0:y1, x0:x1]
        sub_colour[win] = rgb
    return colour
