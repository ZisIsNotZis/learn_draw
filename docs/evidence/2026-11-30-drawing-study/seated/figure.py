"""The full figure: the inherited A-cloth-v8 torso, placed in the reference's own frame,
plus the parts that frame needs and the torso crop could not contain.

Nothing here authors absolute coordinates by hand beyond a stated handful of landmarks
per part: the outlines come from generators (ellipse, annulus, dome, catmull, strip),
because the invariant is that geometry is computed and only a few landmarks are typed.

The build reads no image.  The reference seeded the numbers below while the landmarks
were picked; after that it is closed, and `tests/test_full_figure.py` proves it by
building with the reference absent.
"""
from __future__ import annotations

import dataclasses
import html
import math

from scripts.articulated_construction import Camera, Point, component_faces, triangulate_polygon
from scripts.vector_visibility import visible_regions

from ..lines import Occluders, visible_runs_of_mark
from ..parts import bodice, bow, collar, hair, head, skin, sleeve
from ..parts.frames import (ClothEdge, PartFrame, PlanarPart, SheetPart, StripSurface,
                           plain_geometry)

WIDTH, HEIGHT = 1024, 1400
CAMERA = Camera()

# The crop is image pixels (500,320)-(900,800) at 1:1, and the crop's plane is y-up with
# HEIGHT 480, so the same point in this frame is the crop's plane point plus this shift.
CROP_SHIFT = (500.0, 224.0)

# ---- palette: inherited values are the A-cloth-v8 ones, unchanged -------------------
BACKGROUND_SKY = "#c6d8dc"
BACKGROUND_TEAL = "#56adb8"
BACKGROUND_GREEN = "#add5b1"
HAT_NAVY = "#33405c"
HAT_CROWN = "#3a4a68"
HAT_UNDER = "#262f45"
BRIM_TEAL = "#569cae"
BRIM_TEAL_DARK = "#437c8c"
HAIR_LIT = "#3e73a5"
HAIR_SHADE = "#2f5f92"
HAIR_DEEP = "#27606b"
SHADOW_BLUE = "#16406a"
HAIR_INK = "#233c60"
SKIN = "#f2e3d3"
SKIN_SHADE = "#e3c9bd"
CREAM = "#e2ebe0"
CREAM_SHADE = "#d3e0d5"
MINT = "#cbdfd3"
MINT_SHADE = "#b9d0c6"
DEEP_TEAL = "#20505c"
PALE_BLUE = "#a8c4d4"
COLLAR_BLUE = "#a8c9d7"
EYE_WHITE = "#fbf6ee"
NOSE_SHADE = "#e0b9a4"
PUPIL_GREEN = "#6f9c86"
LINING_PINK = "#e59295"
LINING_ORANGE = "#e0a95f"
BOW_MAGENTA = "#cf4b79"
BOW_DARK = "#a8405f"
PUFF_PINK = "#e0a3ac"
PUFF_PINK_DARK = "#cf8b96"
CUFF_NAVY = "#29354d"
EYE_DARK = "#2c2436"
IRIS = "#dd7f9b"
IRIS_DEEP = "#b8527a"
IRIS_LIGHT = "#7fc4b4"
HIGHLIGHT = "#fdfbf4"
CONTOUR_INK = "#2f3d47"
FOLD_INK = "#5b6a72"

import os as _r9e_os


def _r9e_env(name, default):
    return float(_r9e_os.environ.get(name, default))


R9E_LEN = _r9e_env("R9E_LEN", 64.0)
EDGE_CLASS = _r9e_os.environ.get("R9E_CLASS", "sole")
R9E_W = _r9e_env("R9E_W", 3.1)
R9E_HEEL = _r9e_env("R9E_HEEL", 15.0)
R9E_DX = _r9e_env("R9E_DX", -7.0)
R9E_DY = _r9e_env("R9E_DY", -5.0)


def _r9e_sole(part, length):
    """A heavy edge along the limb's own lower contour, over the last `length` px before its end.

    Read back from `part.outline` rather than typed: a line derived from the shape it describes
    cannot disagree with it. The lower contour is the run of points whose neighbours both sit
    lower on the page -- which is what a sole is, in image coordinates.
    """
    pts = [(p.u, HEIGHT - p.v) for p in part.outline]
    if len(pts) < 8:
        return part
    # The outline does NOT end at the toe: it closes through the instep and back up the shank
    # (measured on c9q: the last 64 px climb from y850 to the ankle, so "the last stretch" found
    # no sole at all and the patch silently did nothing). The sole is the LOWEST run of the outline
    # instead -- the maximum-y window whose neighbours both sit higher on the page.
    ys = [p[1] for p in pts]
    low = max(range(len(pts)), key=lambda i: ys[i])
    # A BAND below the limb's lowest point, not a length of contour. Measured on c9t: walking a
    # 64 px run up from the tip collected points to y1115 -- 109 px above the tip -- so the line
    # climbed the shank and a reader saw it as a lengthwise line SPLITTING the end into two
    # slivers. A sole is the short, nearly level stretch under the tip.
    band = min(max(12.0, length * .32), 26.0)
    floor_y = ys[low]
    keep = [i for i, p in enumerate(pts)
            if floor_y - band <= p[1] <= floor_y + 1.0 and 0 < i < len(pts) - 1]
    keep = sorted(keep)
    if len(keep) < 5:
        return part
    # `ClothEdge` carries PLANE points (v = HEIGHT - y), like every other edge in this file;
    # passing image-space tuples raised `'tuple' object has no attribute 'u'` at emit.
    keep = [Point(pts[i][0], HEIGHT - pts[i][1]) for i in keep]
    edge = ClothEdge(EDGE_CLASS, tuple(keep), part.name,
                     'the sole: the limb\'s own lower contour, read back from the outline')
    return dataclasses.replace(part, edges=part.edges + (edge,))


def _r9e_heel(name, intent, z, ankle, r, dx, dy, fill):
    """A rounded heel behind the ankle: the cue a symmetric sweep cannot carry.

    Measured on c9p: placed at fixed coordinates, this landed as a DISC floating beside the limb
    rather than a heel on it -- the two silhouettes did not touch. Kept switchable (R9E_HEEL=0
    omits it) rather than deleted, because the idea is right and only its attachment is unsolved.
    """
    cx, cy = ankle[0] + dx, ankle[1] + dy
    ring = [(cx + r * math.cos(2 * math.pi * i / 18), cy + r * math.sin(2 * math.pi * i / 18))
            for i in range(18)]
    return planar(name, intent, z, tuple(full(*p) for p in ring), fill=fill)


def _r9e_heel_parts():
    if R9E_HEEL <= 0.5:
        return {}
    return {
        'A-heel-near': _r9e_heel('A-heel-near', 'the heel of the hanging near leg', .218,
                                 (660.0, 1180.0), R9E_HEEL, R9E_DX, R9E_DY, '#e9d3c2'),
        'A-heel-far': _r9e_heel('A-heel-far', 'the heel of the far leg, set a little back', .206,
                                (720.0, 1190.0), R9E_HEEL * .92, R9E_DX, R9E_DY - 2.0, '#6f8296'),
    }


LINE_POLICY = {
    # One readable hierarchy, with no duplicate widths: the outer silhouette carries the
    # figure, free edges turn inside it, and contact/fold marks recede.  Material-specific
    # edges keep their own weight rather than making the whole picture uniformly inked.
    "silhouette": (CONTOUR_INK, 2.4),
    "free_edge": (CONTOUR_INK, 1.9),
    "closure": (CONTOUR_INK, 1.6),
    "contact": (FOLD_INK, 1.35),
    "fold_edge": (FOLD_INK, 0.95),
    "trim": (CUFF_NAVY, 3.5),
    "hair_edge": (HAIR_INK, 2.1),
    "hat_edge": (HAT_UNDER, 2.7),
    "lash": (EYE_DARK, 3.1),
    "sole": (CONTOUR_INK, 3.10),
    "hem": (CUFF_NAVY, 9.5),
}

# ---- frame helpers ------------------------------------------------------------------


def full(x: float, y: float) -> Point:
    """Image pixel (y down) -> plane point (y up) in the 1024 frame."""
    return Point(float(x), HEIGHT - float(y))


def frame(name: str, z: float, grad: tuple[float, float] = (0.0, 0.0)) -> PartFrame:
    """A part frame with local == plane, so authored points are plane points."""
    return PartFrame(name, Point(0.0, 0.0), 0.0, z, grad)


def _rot(x: float, y: float, cx: float, cy: float, deg: float) -> tuple[float, float]:
    a = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))


def ellipse(cx, cy, rx, ry, rot=0.0, n=72):
    """Closed ellipse in image pixels, as plane points."""
    out = []
    for i in range(n):
        th = 2 * math.pi * i / n
        x, y = cx + rx * math.cos(th), cy + ry * math.sin(th)
        x, y = _rot(x, y, cx, cy, rot)
        out.append(full(x, y))
    return tuple(out)


def annulus(cx, cy, rx, ry, thickness, rot=0.0, n=112):
    """A closed band: outer ellipse, then the inner ellipse reversed."""
    k = 1.0 - thickness
    outer = list(ellipse(cx, cy, rx, ry, rot, n))
    inner = list(ellipse(cx, cy, rx * k, ry * k, rot, n))
    return tuple(outer + inner[::-1])


def dome(cx, cy, rx, ry, rot=0.0, n=64):
    """The upper half of an ellipse, closed along its own chord: a crown."""
    pts = []
    for i in range(n + 1):
        th = math.pi + math.pi * i / n
        x, y = cx + rx * math.cos(th), cy + ry * math.sin(th)
        x, y = _rot(x, y, cx, cy, rot)
        pts.append(full(x, y))
    return tuple(pts)


def catmull(landmarks, steps=12, closed=True):
    """A smooth closed/open route through landmarks given in image pixels."""
    from ..parts import families as fam
    pairs = [(float(x), float(HEIGHT - y)) for x, y in landmarks]
    if closed:
        pts = fam._catmull_open(tuple(pairs) + (pairs[0],), steps)
    else:
        pts = fam._catmull_open(tuple(pairs), steps)
    return tuple(Point(float(u), float(v)) for u, v in pts)


def puffs(cx, cy, r, n=3, spread=0.78):
    """A clover of n lobes: the pink bow clusters on the hat brim."""
    return tuple(
        (cx + r * spread * math.cos(2 * math.pi * i / n - math.pi / 2),
         cy + r * spread * math.sin(2 * math.pi * i / n - math.pi / 2))
        for i in range(n))


def fringe(anchors, teeth=3, depth=(232.0, 268.0), arc_samples=10):
    """A fringe from four landmarks: a hairline arc, then teeth whose points are generated.

    The authored input is where the fringe starts and ends, where it peaks, and how far its
    lowest tooth reaches.  How many teeth there are, and how deep each one hangs, is the
    generator's business, so the fringe is not a hand-typed station table.
    """
    left, apex, right, low = anchors
    top = []
    for i in range(arc_samples + 1):
        f = i / arc_samples
        # a quadratic through the two temples with the apex as the control point
        x = (1 - f) ** 2 * left[0] + 2 * (1 - f) * f * apex[0] + f * f * right[0]
        y = (1 - f) ** 2 * left[1] + 2 * (1 - f) * f * apex[1] + f * f * right[1]
        top.append((x, y))
    lower = []
    shallow, deepest = depth
    # Soft scallops, not a saw.  The reference's fringe hangs in rounded waves of unequal
    # depth: the depth is a raised cosine per tooth, and each tooth's amplitude and centre
    # come from a fixed irrational pattern, so the comb never repeats and the build is still
    # identical every time.  A first attempt put sharp V teeth on the brow line and read as
    # a broken hairline; a second put a single deep tooth between the eyes; this is neither.
    samples_per_tooth = 6
    n = teeth * samples_per_tooth
    for i in range(n + 1):
        f = i / n
        tooth = f * teeth
        phase = tooth % 1.0
        amplitude = (1.00, 0.66, 0.88, 0.74, 0.92, 0.60)[int(tooth) % 6]
        wave = (0.5 - 0.5 * math.cos(2 * math.pi * phase)) ** 1.15
        lean = 7.0 * math.sin(int(tooth) * 2.399963)
        x = right[0] + (left[0] - right[0]) * f + lean * math.sin(math.pi * phase)
        taper = 1.0 - (abs(f - 0.5) * 2.0) ** 2 * 0.28
        lower.append((x, shallow + (deepest - shallow) * wave * amplitude * taper))
    return tuple(full(x, y) for x, y in (top + lower))


def fringe_arc(anchors, arc_samples=10):
    """The fringe's hairline: the quadratic the generator draws before the teeth."""
    left, apex, right, _low = anchors
    out = []
    for i in range(arc_samples + 1):
        f = i / arc_samples
        x = (1 - f) ** 2 * left[0] + 2 * (1 - f) * f * apex[0] + f * f * right[0]
        y = (1 - f) ** 2 * left[1] + 2 * (1 - f) * f * apex[1] + f * f * right[1]
        out.append((x, y))
    return out


def ellipse_arc(cx, cy, rx, ry, rot=0.0, t0=0.06, t1=0.94, n=64):
    """The near half of an ellipse, in image pixels, from t0 to t1 times pi.

    t runs 0..1 over the *lower* half (image y grows downward), which is the edge of the
    brim that the hair passes behind.
    """
    out = []
    for i in range(n + 1):
        th = math.pi * (t0 + (t1 - t0) * i / n)
        x = cx + rx * math.cos(th)
        y = cy + ry * math.sin(th)
        x, y = _rot(x, y, cx, cy, rot)
        out.append((x, y))
    return out


def band(centreline, deepest, shallow=3.0, power=0.55):
    """A closed band hanging off a line: the shadow the brim lays where it crosses the hair.

    The centreline is the junction itself, so the band cannot float: one edge is the line
    the brim's silhouette makes and the other is that line let fall by a generated depth.
    """
    n = len(centreline)
    top, bottom = [], []
    for i, (x, y) in enumerate(centreline):
        u = i / max(1, n - 1)
        d = shallow + (deepest - shallow) * math.sin(math.pi * u) ** power
        top.append((x, y))
        bottom.append((x, y + d))
    return tuple(full(x, y) for x, y in (top + bottom[::-1]))


def windowed(points, x0, x1):
    return [(x, y) for x, y in points if x0 <= x <= x1]


def clover(cx, cy, r, rot=0.0, lobes=3, spread=0.80, n=120):
    """The exact boundary of n overlapping circles round a centre, as a polar function.

    A union of discs arranged round one point is star-shaped about that point, so its
    boundary is one closed curve with no self-intersection: for each direction the
    radius is the furthest intersection with any lobe.  No arc stitching, no crossing.
    """
    d = r * spread
    phis = [2 * math.pi * i / lobes - math.pi / 2 + math.radians(rot) for i in range(lobes)]
    out = []
    for k in range(n):
        th = 2 * math.pi * k / n
        best = 0.0
        for phi in phis:
            a = th - phi
            b = d * math.cos(a)
            c2 = r * r - d * d * math.sin(a) ** 2
            if c2 <= 0.0:
                continue
            best = max(best, b + math.sqrt(c2))
        out.append((cx + best * math.cos(th), cy + best * math.sin(th)))
    return tuple(full(x, y) for x, y in out)


def lerp2(a, b, f: float):
    return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)


def flat_mark(points, z: float):
    """Plane points -> the 3D polyline a sheet mark is, sitting just in front of its part."""
    return tuple((p.u, p.v, z) for p in points)


def edges(name: str, rows) -> tuple:
    """`rows` = [(class, points, intent)] -> ClothEdges in the part's own coordinates."""
    return tuple(ClothEdge(cls, tuple(points), name, intent) for cls, points, intent in rows)


def planar(name, intent, z, outline, rows=(), fill=CREAM, authored=(), grad=(0.0, 0.0)):
    return PlanarPart(name=name, intent=intent, frame=frame(name, z, grad), outline=outline,
                      edges=edges(name, rows), fill=fill,
                      anchors={}, authored=authored)


# ---- inherited torso, shifted -------------------------------------------------------


def _shift_frame(f: PartFrame) -> PartFrame:
    return dataclasses.replace(f, origin=Point(f.origin.u + CROP_SHIFT[0],
                                               f.origin.v + CROP_SHIFT[1]))


def shift_planar(part: PlanarPart) -> PlanarPart:
    return dataclasses.replace(part, frame=_shift_frame(part.frame))


def shift_sheet(part: SheetPart) -> SheetPart:
    dx, dy = CROP_SHIFT
    grid = tuple(tuple((x + dx, y + dy, z) for (x, y, z) in row) for row in part.grid)
    anchors = {k: ((v[0][0] + dx, v[0][1] + dy, v[0][2]), v[1]) for k, v in part.anchors.items()}
    return dataclasses.replace(part, grid=grid, anchors=anchors)


# The torso is a composition transform, not an edit: the inherited parts keep their own
# bytes, and the frame places them.  The reference's shoulder mass is wider than the crop
# frame's, so the whole torso group is scaled about one point on the body's axis.
# Tried at 1.10 and rejected: scaling the torso group about the body's axis pushed the
# chest bow up over the collar and the chin (the bow is a sheet whose own grid carries the
# knot's place), and the collar disappeared under it.  The figure is composed, not scaled:
# the torso's width is set by where the inherited parts land, and widening it has to be done
# by re-cutting the bodice, not by a single factor over a group.
TORSO_SCALE = 1.0
BOW_SCALE = 1.16
TORSO_ABOUT_XY = (700.0, 560.0)


def scale_about_xy(points):
    """Scale authored image-pixel points about the torso's axis."""
    cx, cy = TORSO_ABOUT_XY
    return tuple((cx + (x - cx) * TORSO_SCALE, cy + (y - cy) * TORSO_SCALE) for x, y in points)


def _scale_local(points, origin, cx, cy, factor):
    out = []
    for p in points:
        lx, ly = p.u - origin.u, p.v - origin.v
        out.append(Point(origin.u + cx + (lx - cx) * factor,
                         origin.v + cy + (ly - cy) * factor))
    return tuple(out)


def scale_planar(part: PlanarPart, factor, plane_cx, plane_cy) -> PlanarPart:
    origin = part.frame.origin
    cx, cy = plane_cx - origin.u, plane_cy - origin.v
    edges = tuple(dataclasses.replace(e, points=_scale_local(e.points, origin, cx, cy, factor))
                  for e in part.edges)
    anchors = {k: dataclasses.replace(a, point=_scale_local((a.point,), origin, cx, cy, factor)[0])
               for k, a in part.anchors.items()}
    return dataclasses.replace(part,
                               outline=_scale_local(part.outline, origin, cx, cy, factor),
                               edges=edges, anchors=anchors)


def scale_sheet(part: SheetPart, factor, plane_cx, plane_cy, plane_y) -> SheetPart:
    def f(xyz):
        return (plane_cx + (xyz[0] - plane_cx) * factor,
                plane_cy + (xyz[1] - plane_cy) * factor, xyz[2])
    grid = tuple(tuple(f(p) for p in row) for row in part.grid)
    return dataclasses.replace(part, grid=grid)


def shift_points(points):
    dx, dy = CROP_SHIFT
    return tuple((x + dx, y + dy, z) for (x, y, z) in points)


def inherited():
    """The A-cloth-v8 assembly, unchanged, moved into this frame."""
    head_parts = head.build()
    collar_parts, opening = collar.build()
    left_root = collar_parts["A-collar-left"].plane_anchor("R")[0]
    right_root = collar_parts["A-collar-right"].plane_anchor("R")[0]
    bodice_parts = bodice.build(opening["Q_plane"], left_root, right_root)
    skin_parts, _ = skin.build(collar_parts, head_parts)
    sleeve_parts = sleeve.build(bodice)
    bow_parts, bow_marks, bow_meta = bow.build()
    hair_parts, hair_marks, hair_meta = hair.build()

    parts, marks = {}, []
    for group in (head_parts, collar_parts, bodice_parts, skin_parts, sleeve_parts, bow_parts,
                  hair_parts):
        for name_, part in group.items():
            parts[name_] = shift_sheet(part) if isinstance(part, SheetPart) else shift_planar(part)
    for name_, owner, cls, points, ink in list(bow_marks) + list(hair_marks):
        marks.append((name_, owner, cls, shift_points(points), ink))
    return parts, marks, dict(opening=opening, bow=bow_meta, hair=hair_meta)


def _r8_translate(parts):
    """Keep the INHERITED parts at the same image y when HEIGHT changes.

    The inherited assembly was authored in the crop's y-up plane (CROP_SHIFT), so its plane
    coordinates do not see HEIGHT.  assemble_full writes y = HEIGHT - v, so raising HEIGHT by
    dv slides every inherited part down the picture by dv while the parts authored in this file
    (hat, hair, skirt, limbs) stay put -- measured on tall2: the bow and the sleeves landed on
    the lap.  Translating the inherited parts by +dv in v restores their image y exactly.
    """
    dv = float(HEIGHT) - 1024.0
    if not dv:
        return parts
    out = {}
    for name, part in parts.items():
        if isinstance(part, SheetPart):
            out[name] = dataclasses.replace(
                part, grid=tuple(tuple((p[0], p[1] + dv, p[2]) for p in row)
                                 for row in part.grid))
        elif isinstance(part, PlanarPart):
            frame = dataclasses.replace(part.frame,
                                        origin=Point(part.frame.origin.u,
                                                     part.frame.origin.v + dv))
            out[name] = dataclasses.replace(part, frame=frame)
        else:
            out[name] = part
    return out


# ---- the composition's landmarks ----------------------------------------------------
# One dict, so a tuning round is an edit here and nowhere else.  Every number is an
# image-pixel landmark read off the reference's crop while the layout was authored; the
# build itself never opens the image.

LAYOUT = dict(
    # the hat: a wide brim seen from below-left, its underside teal, its top face navy
    brim_centre=(680.0, 146.0), brim_rx=286.0, brim_ry=168.0, brim_rot=23.0,
    crown_centre=(806.0, 148.0), crown_rx=152.0, crown_ry=134.0,
    puff_top=(658.0, 52.0), puff_top_r=31.0,
    puff_right=(906.0, 190.0), puff_right_r=41.0,
    # the face, and the fringe that leaves only the lower half of it showing
    chin=(684.0, 384.0),
    # Measured off the reference at 4x (ref/face-4x.png): the far eye is 33 px wide and the
    # near eye 47, the chin is at (685,370), the far cheek is behind the hair at 616 and the
    # near jaw runs to 775.  The face is a three-quarter view, not a frontal oval with a
    # turned gaze: the far side is compressed, the near cheek bulges, and the features sit
    # right of the centre line.
    # Four landmarks drive the whole three-quarter face: chin, compressed far temple,
    # skull top and full near cheek.  The sampled boundary is generated below.
    face_ring=((686.0, 374.0), (622.0, 276.0), (690.0, 174.0), (766.0, 292.0)),
    eye_left=(640.0, 286.0), eye_right=(728.0, 282.0),
    eye_left_r=(16.0, 22.0), eye_right_r=(23.5, 24.0),
    bangs_anchors=((552.0, 212.0), (662.0, 116.0), (812.0, 220.0), (688.0, 292.0)),
    bang_teeth=4, bang_depth=(246.0, 286.0),
    # the neck
    neck_q=((660.0, 372.0), (710.0, 372.0), (714.0, 428.0), (658.0, 428.0)),
    neck_hollow=((624.0, 398.0), (748.0, 398.0), (756.0, 486.0), (616.0, 486.0)),
    # the sailor collar, cut for this frame's neck opening (the inherited pair was cut for a
    # chin 58 px lower and reads as a sliver here)
    collar_left=((692.0, 386.0), (628.0, 406.0), (566.0, 456.0), (556.0, 528.0),
                 (614.0, 506.0), (664.0, 470.0), (686.0, 440.0)),
    collar_right=((700.0, 386.0), (766.0, 404.0), (822.0, 452.0), (826.0, 526.0),
                  (766.0, 502.0), (718.0, 466.0), (706.0, 438.0)),
    _torso_note="the collar, neck and hollow follow TORSO_SCALE, so no seam opens",
    # hair: a mass behind the head, and two falls that hang in front of the shoulders
    hair_back_route=((500.0, 1052.0), (548.0, 300.0), (700.0, 214.0), (930.0, 1052.0)),
    # The falls flare at the shoulders and gather at the hem.  Straight-sided curtains were
    # the first shape and they read as a wig: the reference's hair is a lens — wide where it
    # passes the shoulders, gathered where it ends.
    # The two falls are not the same length: in the reference the hair on her right ends in
    # a curl at the waist while the fall on her left runs to the frame's bottom.  Two equal
    # curtains read as a wig; the asymmetry is what makes it hair.
    fall_left_poly=((598.0, 194.0), (534.0, 300.0), (452.0, 486.0), (470.0, 646.0),
                    (566.0, 688.0), (596.0, 640.0), (540.0, 470.0), (566.0, 372.0)),
    fall_right_poly=((762.0, 192.0), (824.0, 296.0), (890.0, 470.0), (952.0, 704.0),
                     (968.0, 1044.0), (910.0, 1032.0), (876.0, 700.0), (806.0, 400.0)),
    lock_left=((574.0, 250.0), (528.0, 486.0), (516.0, 736.0)),
    curl_left=((572.0, 664.0), (524.0, 700.0), (500.0, 674.0), (516.0, 640.0)),
    streamer=((556.0, 300.0), (446.0, 402.0), (278.0, 516.0), (300.0, 580.0)),
    lock_right=((760.0, 258.0), (786.0, 492.0), (800.0, 740.0)),
    fall_wave=(9.0, 1.6, 0.4),
    # the waist: a gathered band across the blouse, with its peplum flaring below
    waist_band=((590.0, 666.0), (700.0, 660.0), (812.0, 672.0), (809.0, 700.0),
                (700.0, 694.0), (587.0, 700.0)),
    # the blouse's own sides, which the crop's frame cut inside: the reference's bodice is a
    # blouse from shoulder to waist, not the narrow column the inherited part lands as here
    bodice_left=((604.0, 452.0), (572.0, 470.0), (560.0, 560.0), (566.0, 650.0),
                 (592.0, 700.0), (616.0, 690.0), (610.0, 520.0)),
    bodice_right=((800.0, 450.0), (834.0, 468.0), (846.0, 558.0), (840.0, 648.0),
                  (812.0, 700.0), (788.0, 690.0), (794.0, 518.0)),
    # Her left arm carries the visible hand at viewer-right.  Her right arm leaves the
    # viewer-left cuff and disappears behind the skirt, exactly where the reference hides
    # the hand; both routes are generated strips from three attachment landmarks.
    far_arm_route=((588.0, 544.0), (568.0, 630.0), (548.0, 724.0)),
)


def field_ribbon(route, half_width):
    """A thin generated background ribbon from at most four centreline landmarks."""
    centre = catmull(route, steps=12, closed=False)
    left, right = [], []
    for i, p in enumerate(centre):
        a = centre[max(0, i - 1)]
        b = centre[min(len(centre) - 1, i + 1)]
        dx, dy = b.u - a.u, b.v - a.v
        n = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / n, dx / n
        taper = math.sin(math.pi * i / max(1, len(centre) - 1)) ** 0.35
        w = half_width * taper
        left.append(Point(p.u + nx * w, p.v + ny * w))
        right.append(Point(p.u - nx * w, p.v - ny * w))
    return tuple(left + right[::-1])


def field():
    """Curved sky/ground masses and floating ribbons, all behind the figure."""
    # The teal horizon and mint bank are generated curves, not angular horizontal bands.
    ground_edge = catmull(((0.0, 354.0), (310.0, 314.0), (650.0, 398.0), (1024.0, 310.0)),
                          steps=14, closed=False)
    ground = tuple(ground_edge) + (full(1024, HEIGHT), full(0, HEIGHT))
    mint_edge = catmull(((0.0, 518.0), (176.0, 592.0), (420.0, 506.0), (574.0, 430.0)),
                        steps=14, closed=False)
    bank = (full(0, HEIGHT), full(0, 518)) + tuple(mint_edge) + (full(418, HEIGHT),)
    return [
        ("A-field-ground", ground, BACKGROUND_TEAL),
        ("A-field-bank", bank, BACKGROUND_GREEN),
        ("A-field-ribbon-high", field_ribbon(((8.0, 430.0), (116.0, 398.0),
                                               (244.0, 444.0), (332.0, 410.0)), 5.0),
         LINING_PINK),
        ("A-field-ribbon-low", field_ribbon(((-8.0, 690.0), (98.0, 650.0),
                                              (210.0, 706.0), (304.0, 668.0)), 4.0),
         CREAM),
        ("A-field-ribbon-curl", field_ribbon(((46.0, 774.0), (126.0, 730.0),
                                               (206.0, 782.0), (252.0, 748.0)), 3.2),
         LINING_ORANGE),
    ]


# ---- the hat -----------------------------------------------------------------------

def hat_parts():
    L = LAYOUT
    bx, by = L["brim_centre"]
    underside = planar("A-hat-brim-under", "the brim's teal underside, seen from below-left",
                       0.20, ellipse(bx, by, L["brim_rx"], L["brim_ry"], L["brim_rot"]),
                       rows=[("silhouette",
                              ellipse(bx, by, L["brim_rx"], L["brim_ry"], L["brim_rot"]),
                              "the brim's outer edge")],
                       fill=BRIM_TEAL, authored=(("brim_centre", L["brim_centre"]),))
    brim_top = dome(bx, by, L["brim_rx"], L["brim_ry"], L["brim_rot"])
    top = planar("A-hat-brim-top", "the brim's navy top face on the far side of its axis", 0.21,
                 brim_top,
                 rows=[("free_edge", brim_top, "the top face's exposed far edge")],
                 fill=HAT_NAVY, authored=(("brim_top_axis", L["brim_centre"]),))
    cx, cy = L["crown_centre"]
    crown_shape = dome(cx, cy, L["crown_rx"], L["crown_ry"], L["brim_rot"])
    crown = planar("A-hat-crown", "the crown dome standing on the brim's top face", 0.22,
                   crown_shape,
                   rows=[("hat_edge", crown_shape, "the crown meeting the brim")],
                   fill=HAT_CROWN, authored=(("crown_centre", L["crown_centre"]),))
    px, py = L["puff_top"]
    puff_top = planar("A-hat-puff-top", "the pink cluster at the crown's back", 0.24,
                      clover(px, py, L["puff_top_r"], rot=14.0),
                      rows=[("free_edge", clover(px, py, L["puff_top_r"], rot=14.0),
                             "the puff's edge")],
                      fill=PUFF_PINK, authored=(("puff_top", L["puff_top"]),))
    qx, qy = L["puff_right"]
    puff_right = planar("A-hat-puff-right", "the pink cluster at the brim's right edge", 0.24,
                        clover(qx, qy, L["puff_right_r"], rot=-16.0),
                        rows=[("free_edge", clover(qx, qy, L["puff_right_r"], rot=-16.0),
                               "the puff's edge")],
                        fill=PUFF_PINK, authored=(("puff_right", L["puff_right"]),))
    return {"A-hat-brim-under": underside, "A-hat-brim-top": top, "A-hat-crown": crown,
            "A-hat-puff-top": puff_top, "A-hat-puff-right": puff_right}


def shadow_parts():
    """T4's missing relation: where the brim crosses the hair, the hair carries its shadow.

    The reference answers this narrowly.  Sampling it along the junction — (600,215),
    (720,205), (800,250), (840,280), (860,310) — gives the *same* lit blue everywhere,
    with one very dark line (0,50,91) exactly at the junction.  So the brim's shadow here
    is a contact line on the hair, not a soft band across it: the hair goes into the
    brim's shadow at the line and comes out of it as a line's width of dark, which is what
    the reference draws.  A broad band was tried first and deleted: the brim's near edge
    is at eye height on the falls, where the hair is in front of the brim and cannot be
    shaded by it.
    """
    L = LAYOUT
    line = fringe_arc(L["bangs_anchors"])
    return {
        "A-shadow-fringe": planar(
            "A-shadow-fringe", "the brim's shadow on the fringe: a contact line along their "
                               "junction, as the reference draws it", 0.51,
            band(line, deepest=7.0, shallow=2.0, power=0.4), fill=SHADOW_BLUE),
    }


# ---- the head ----------------------------------------------------------------------

def head_parts():
    L = LAYOUT
    chin, far_temple, skull_top, near_cheek = L["face_ring"]
    # A generated asymmetric oval through four measured landmarks.  The far side stays
    # compressed while the near cheek carries the turn, so the head cannot read frontal.
    ring = catmull((chin, far_temple, skull_top, near_cheek))
    face = planar("A-face", "the narrow three-quarter face: compressed far side and full near cheek", 0.30,
                  ring, rows=[("silhouette", ring, "the face's outer boundary")],
                  fill=SKIN, authored=tuple((f"face_{i}", p) for i, p in enumerate(L["face_ring"])))
    neck_q = L["neck_q"]
    neck = planar("A-neck", "the neck between the chin and the collar's opening", 0.315,
                  catmull(scale_about_xy(neck_q)), fill=SKIN_SHADE,
                  rows=[("contact", (full(*neck_q[0]), full(*neck_q[1])), "the jaw's underside")],
                  authored=tuple((f"neck_{i}", p) for i, p in enumerate(neck_q)))
    anchors = L["bangs_anchors"]
    edge = fringe(anchors, teeth=L["bang_teeth"], depth=L["bang_depth"])
    # The collar's opening is wider than the neck, and the inherited collar was cut for a
    # chin 58 px lower, so background showed through the two gaps beside the neck (sampled:
    # #56adb8 at (640,395) and (720,415)).  The hollow fills the opening behind the neck.
    hollow = planar("A-neck-hollow", "the shadowed hollow of the collar's opening, behind the "
                                     "neck", 0.29, catmull(scale_about_xy(L["neck_hollow"])),
                    fill=SKIN_SHADE,
                    authored=(("hollow_top", L["neck_hollow"][0]),))
    collar_out = {}
    for side, poly in (("left", scale_about_xy(L["collar_left"])),
                       ("right", scale_about_xy(L["collar_right"]))):
        name = f"A-collar-{side}"
        collar_out[name] = planar(
            name, f"the {side} leaf of the sailor collar, from the neck opening over the "
                  f"shoulder", 0.47, catmull(poly),
            rows=[("free_edge", catmull(poly), "the leaf's own edge")],
            fill=COLLAR_BLUE, authored=(("neck", poly[0]), ("shoulder", poly[1]),
                                        ("front", poly[3])))
    bang = planar("A-hair-bangs", "the fringe: hair falling over the forehead in points", 0.34,
                  edge, rows=[("hair_edge", edge, "the fringe's edge")],
                  fill=HAIR_SHADE,
                  authored=tuple((f"bang_{i}", a) for i, a in enumerate(anchors)))
    return {"A-face": face, "A-neck": neck, "A-neck-hollow": hollow,
            "A-hair-bangs": bang, **collar_out}


def nose_mark():
    """The nose: one short stroke where the face turns, off the centre line."""
    return ("A-nose", "A-face", "fold_edge",
            flat_mark(catmull(((674.0, 316.0), (678.0, 323.0), (675.0, 328.0)),
                              steps=8, closed=False), 0.345), NOSE_SHADE)


def eye_parts():
    L = LAYOUT
    radii = {"left": L["eye_left_r"], "right": L["eye_right_r"]}
    out = {}
    for side, (ex, ey) in (("left", L["eye_left"]), ("right", L["eye_right"])):
        rx, ry = radii[side]
        # An eye is a sclera, an iris that does not fill it, a pupil and a catchlight, with
        # the lash as a separate heavy line above.  A dark disc behind a pink disc reads as
        # a goggle: that is what it was, and that is what this replaces.
        # The downcast eye is a shallow almond, not the inherited full-height disc.  Its
        # iris sits low and off-centre, so the upper lid covers its top by reading rather
        # than by an authored visibility cut; every layer remains its own owned shape.
        sclera_ry = ry * 0.43
        gaze_x, gaze_y = ex - rx * 0.20, ey + ry * 0.18
        out[f"A-eye-{side}"] = planar(f"A-eye-{side}", f"the {side} eye's shallow sclera", 0.36,
                                      ellipse(ex, ey, rx * 1.02, sclera_ry, -6),
                                      fill=EYE_WHITE, authored=((f"eye_{side}", (ex, ey)),))
        out[f"A-iris-{side}"] = planar(f"A-iris-{side}", f"the {side} iris, down and toward "
                                                          f"her own right under the lid",
                                       0.365,
                                       ellipse(gaze_x, gaze_y, rx * 0.52, sclera_ry * 0.82, -6),
                                       fill=IRIS)
        out[f"A-iris-deep-{side}"] = planar(f"A-iris-deep-{side}",
                                            f"the lower shade of the {side} iris", 0.37,
                                            ellipse(gaze_x, gaze_y + sclera_ry * 0.28,
                                                    rx * 0.38, sclera_ry * 0.36, -6),
                                            fill=IRIS_DEEP)
        out[f"A-pupil-{side}"] = planar(f"A-pupil-{side}", f"the {side} pupil", 0.372,
                                        ellipse(gaze_x, gaze_y, rx * 0.16, sclera_ry * 0.28, -6),
                                        fill=PUPIL_GREEN)
        out[f"A-glint-{side}"] = planar(f"A-glint-{side}", f"the {side} eye's catchlight", 0.375,
                                        ellipse(gaze_x - rx * 0.20, gaze_y - sclera_ry * 0.18,
                                                rx * 0.11, sclera_ry * 0.15, -6),
                                        fill=HIGHLIGHT)
    lash_marks = []
    for side, (ex, ey) in (("left", L["eye_left"]), ("right", L["eye_right"])):
        rx, ry = radii[side]
        # Three anchors describe each generated curve.  The heavy upper lash slopes down
        # toward the nose; the lighter crease echoes it above, making the shy lowered lid
        # legible at 1:1 without turning the whole eye into a black outline.
        lash = ((ex - rx, ey - 1.0), (ex, ey - ry * 0.48), (ex + rx, ey + 1.5))
        lid = ((ex - rx * 0.82, ey - ry * 0.42),
               (ex, ey - ry * 0.68), (ex + rx * 0.78, ey - ry * 0.34))
        lash_marks.append((f"A-lash-{side}", f"A-eye-{side}", "lash",
                           flat_mark(catmull(lash, steps=10, closed=False), 0.38), EYE_DARK))
        lash_marks.append((f"A-lid-{side}", f"A-eye-{side}", "fold_edge",
                           flat_mark(catmull(lid, steps=10, closed=False), 0.38), EYE_DARK))
    out["_lash_marks"] = lash_marks
    out["A-brow-left"] = planar("A-brow-left", "the far eyebrow, softly lowered", 0.335,
                                catmull(((610.0, 247.0), (634.0, 242.0), (658.0, 247.0)),
                                        steps=8, closed=False), fill=HAIR_INK)
    out["A-brow-right"] = planar("A-brow-right", "the near eyebrow, softly lowered", 0.335,
                                 catmull(((710.0, 245.0), (736.0, 240.0), (760.0, 247.0)),
                                         steps=8, closed=False), fill=HAIR_INK)

    out["A-mouth"] = planar("A-mouth", "the small downturned mouth", 0.35,
                            ellipse(690.0, 348.0, 5.5, 1.7, -8), fill="#c98a84")
    return out


# ---- hair: the mass behind, the two falls in front ---------------------------------

def _strip(route, width, depth, wave=None, samples=48):
    from ..parts import families as fam
    dense = fam._catmull_open(tuple((x, HEIGHT - y) for x, y in route), 14)
    count = len(dense) - 1

    def _offset(t):
        if wave is None:
            return 0.0
        amplitude, cycles, phase = wave
        # ramped in over the first quarter, so the attachment at the head is unbroken
        return amplitude * min(1.0, t / 0.28) * math.sin(2 * math.pi * cycles * t + phase)

    def spine(t):
        u = t * count
        i = min(count - 1, int(u))
        f = u - i
        a, b = dense[i], dense[i + 1]
        x = a[0] + (b[0] - a[0]) * f
        y = a[1] + (b[1] - a[1]) * f
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        if length > 1e-12:
            off = _offset(t)
            x += (-dy / length) * off
            y += (dx / length) * off
        return (x, y)

    def half_width(t):
        # the wave moves the spine and shrinks the width by the same amount, so the
        # outer edge stays where the route put it and only the inner edge breaks
        return max(2.0, width(t) - abs(_offset(t)))

    def depth_at(t):
        return depth(t)

    return StripSurface(spine=spine, half_width=half_width, depth=depth_at)


def hair_parts():
    L = LAYOUT
    out, marks = {}, []
    # Depth .12 sits behind every body part (skirt .240/.262, limbs .200/.217, hand .295), so the
    # mass frames the figure from behind instead of painting over the lap and between the limbs.
    back = _strip(L["hair_back_route"],
                  lambda t: 10.0 + 96.0 * math.sin(math.pi * min(1.0, max(0.0, t))) ** 0.5,
                  lambda t: 0.055)
    out["A-hair-back"] = SheetPart(
        name="A-hair-back", intent="the hair mass behind the head and above the shoulders",
        front_fill=HAIR_LIT, back_fill=HAIR_SHADE,
        grid=back.grid(samples=56, cols=3), anchors={},
        authored=tuple((f"hair_back_{i}", p) for i, p in enumerate(L["hair_back_route"])))
    # The falls are closed curtains, not strips.  A strip's two edges are one generator's
    # offset, so its inner edge is a straight line however the width is tuned; a fall of
    # hair needs its outer edge on the figure's silhouette and its inner edge clear of the
    # bodice.  That is two shapes, so it is two polygons.
    for name, poly, fill, shade in (
            ("A-hair-fall-left", L["fall_left_poly"], HAIR_LIT, HAIR_SHADE),
            ("A-hair-fall-right", L["fall_right_poly"], HAIR_SHADE, HAIR_DEEP)):
        outer = (poly[0], poly[1], poly[2], poly[3])
        inner = (poly[0], poly[7], poly[6], poly[5])
        out[name] = planar(name, "one long fall of hair hanging in front of the shoulder "
                                 f"({name.split('-')[-1]})", 0.50, catmull(poly),
                           rows=[("hair_edge", catmull(poly), "the fall's own edge")],
                           fill=fill, authored=(("fall_top", poly[0]), ("fall_outer", poly[3]),
                                                ("fall_hem", poly[4])))
        # The fall's rounded read: a shaded band along its inner edge, inset from that edge
        # by a fraction of the way to the outer edge, so the curtain is lit on the outside
        # and dark where it turns away.  Two tones on one mass, not a flat fill.
        turn = 0.42
        shade_poly = (inner[0], inner[1], inner[2], inner[3],
                      lerp2(inner[3], outer[3], turn), lerp2(inner[2], outer[2], turn),
                      lerp2(inner[1], outer[1], turn))
        out[name + "-shade"] = planar(
            name + "-shade", "the shaded turn of the same fall, along its inner edge", 0.501,
            catmull(shade_poly), fill=shade,
            authored=(("turn", 0.0),))
        # Strands run inside the curtain: each one is a fraction of the way from the
        # outer edge to the inner edge, at three heights, from the parting down.  Offsetting
        # the landmarks instead put them outside the curtain and across the hat brim.
        for k, share in enumerate((0.30, 0.55, 0.78)):
            marks.append((f"{name}-strand-{k}", name, "fold_edge",
                          flat_mark(catmull((lerp2(outer[0], inner[0], share),
                                             lerp2(outer[1], inner[1], share),
                                             lerp2(outer[2], inner[2], share),
                                             lerp2(outer[3], inner[3], share)),
                                            steps=10, closed=False), 0.505),
                          HAIR_INK))
    streamer = _strip(L["streamer"],
                      lambda t: 0.7 + 20.3 * (1.0 - t) ** 1.25, lambda t: 0.53)
    out["A-hair-streamer"] = SheetPart(
        name="A-hair-streamer",
        intent="the thin lock that sweeps out to her left and hooks at the end",
        front_fill=HAIR_LIT, back_fill=HAIR_SHADE,
        grid=streamer.grid(samples=44, cols=3), anchors={},
        authored=tuple((f"streamer_{i}", p) for i, p in enumerate(L["streamer"])))
    marks.append(("A-hair-streamer-edge-front", "A-hair-streamer", "hair_edge",
                  streamer.edge(0, 1, 1.0, 80), HAIR_INK))
    marks.append(("A-hair-streamer-edge-back", "A-hair-streamer", "hair_edge",
                  streamer.edge(0, 1, -1.0, 80), HAIR_INK))
    curl = _strip(L["curl_left"], lambda t: 17.0 - 9.0 * t, lambda t: 0.545)
    out["A-hair-curl-left"] = SheetPart(
        name="A-hair-curl-left",
        intent="the curl the fall on her right ends in, instead of a cut hem",
        front_fill=HAIR_LIT, back_fill=HAIR_SHADE,
        grid=curl.grid(samples=26, cols=3), anchors={},
        authored=tuple((f"curl_{i}", p) for i, p in enumerate(L["curl_left"])))
    marks.append(("A-hair-curl-left-edge-front", "A-hair-curl-left", "hair_edge",
                  curl.edge(0, 1, 1.0, 50), HAIR_INK))
    marks.append(("A-hair-curl-left-edge-back", "A-hair-curl-left", "hair_edge",
                  curl.edge(0, 1, -1.0, 50), HAIR_INK))
    for name, route, w in (("A-hair-lock-left", L["lock_left"], 13.0),
                           ("A-hair-lock-right", L["lock_right"], 14.0)):
        surface = _strip(route, lambda t, w=w: w * (1.15 - 0.9 * t), lambda t: 0.52,
                         wave=(4.0, 1.1, 0.9))
        out[name] = SheetPart(name=name, intent="one thin lock of hair in front of the shoulder",
                              front_fill=HAIR_LIT, back_fill=HAIR_DEEP,
                              grid=surface.grid(samples=28, cols=3), anchors={},
                              authored=tuple((f"{name}_{i}", p) for i, p in enumerate(route)))
        marks.append((f"{name}-edge-front", name, "hair_edge", surface.edge(0, 1, 1.0, 60),
                      HAIR_INK))
        marks.append((f"{name}-edge-back", name, "hair_edge", surface.edge(0, 1, -1.0, 60),
                      HAIR_INK))
    marks.append(("A-hair-back-edge-front", "A-hair-back", "hair_edge",
                  back.edge(0, 1, 1.0, 100), HAIR_INK))
    marks.append(("A-hair-back-edge-back", "A-hair-back", "hair_edge",
                  back.edge(0, 1, -1.0, 100), HAIR_INK))
    return out, marks


# ---- the seated lower mass ---------------------------------------------------------

def waist_parts():
    """The waist the blouse has and this figure did not.

    The reference's torso is not a column: the blouse gathers into a band at the waist
    (sampled at (700,690) it is the same cream as the bodice, so the band is read from its
    edges, not its tone) and the skirt flares below it.  The band is a new part laid over
    the inherited bodice, with the gather's own strokes on it, because the inherited bodice
    is a shared part and is not edited.
    """
    L = LAYOUT
    sides = {}
    for side, poly in (("left", L["bodice_left"]), ("right", L["bodice_right"])):
        name = f"A-bodice-side-{side}"
        sides[name] = planar(name, f"the {side} tonal continuation of the same blouse", 0.30,
                             catmull(poly), rows=[], fill=CREAM,
                             authored=(("shoulder", poly[0]), ("waist", poly[4])))
    band = planar("A-waist-band", "the gathered waist tone, without a boxed perimeter", 0.32,
                  catmull(L["waist_band"]), rows=[], fill=CREAM_SHADE,
                  authored=(("band_left", L["waist_band"][0]),
                            ("band_right", L["waist_band"][2])))
    gathers = []
    for i in range(6):
        x = 606.0 + 33.0 * i
        gathers.append((f"A-waist-gather-{i}", "A-waist-band", "fold_edge",
                        flat_mark((full(x, 664.0 + 2.0 * (i % 2)),
                                   full(x + 3.0, 706.0 - 2.0 * (i % 3))), 0.325), FOLD_INK))
    sides["A-waist-band"] = band
    return sides, gathers


def bodice_to_waist(part):
    """End the inherited blouse inside the waist band; its old crop had no end here."""
    # Cut the pattern at the band's internal section, *not* at a computed visible edge.
    # The lap/band still decide what remains visible, through the ordinary depth pass.
    section = (LAYOUT["waist_band"][1][1] + LAYOUT["waist_band"][4][1]) / 2 + 13
    height = 1024.0 - section   # crop-frame constant: the inherited part does not see HEIGHT
    points = tuple(part.frame.to_plane(p) for p in part.outline)
    shortened = []
    for p, q in zip(points[-1:] + points[:-1], points):
        a, b = p.v >= height, q.v >= height
        if a != b:
            f = (height - p.v) / (q.v - p.v)
            shortened.append(Point(p.u + (q.u - p.u) * f, height))
        if b:
            shortened.append(q)
    return dataclasses.replace(part, outline=tuple(part.frame.to_local(p) for p in shortened),
                               intent="the blouse ends inside the gathered band above the lap", edges=())


# The two flexed legs leave the same loaded hip but turn at their own knees.
# Shank axes end beyond the crop; no foot geometry is needed in this frame.
HIP = (730., 817.)
NEAR_KNEE = (376., 758.)
FAR_KNEE = (488., 867.)

# --- limb route, independent of the skirt's outline anchors (patch_legs3) -------------------
SKIRT_NEAR_KNEE = (376., 758.)
SKIRT_FAR_KNEE = (488., 867.)
LEG_NEAR_KNEE = (545.0, 845.0)
LEG_FAR_KNEE = (715.0, 840.0)
LEG_NEAR_EXIT = (660.0, 986.0)
LEG_FAR_EXIT = (430.0, 1070.0)

# --- round 6: the visible limb terminates in the frame (patch_limb) -------------------------
LEG_NEAR_ANKLE = LEG_NEAR_EXIT     # unused: lower_parts routes directly
# The foot is a lobe off the shank's end: LENGTH in px, TURN in degrees from the shank direction.
LEG_NEAR_TOE_LEN = 60
LEG_NEAR_TOE_TURN = -40
LEG_NEAR_TOE_W = 7          # half the toe face: a foot stops on an edge, not a point
# knee -> calf -> ankle pinch.  Round 5 measured a constant 60 px band (cv 6.4%,
# `work/limbprofile.py`): a tube.  The calf bulges past the knee's width and the ankle pinches,
# which is the one section change a leg has and a band does not.
STATIONS_NEAR = ((0.0, 37.0), (0.14, 33.0), (0.34, 35.0), (0.60, 28.0),
                 (0.78, 23.0), (1.0, 21.0))
LEG_NEAR_ELBOW = (766.0, 909.0)
LEG_FAR_ELBOW = (432.0, 909.0)
NEAR_EXIT = (650.0, 1070.)
FAR_EXIT = (651.0, 1070.)


def mix(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def offset(p, dx, dy):
    return p[0] + dx, p[1] + dy


def profile(name, intent, z, controls, fill, *, authored=()):
    return planar(name, intent, z, catmull(controls, steps=8), fill=fill, authored=authored)


def limb(name, joints, z, fill, stations, toe_len=0.0, toe_turn=0.0, toe_w=6.5):
    # Verified arc rule (round 5, work/limbgeom.py) with two structural guarantees added in
    # round 8: the centreline never repeats a point, and the foot lobe never re-uses the cap's
    # corners.  Without them a long shank produces sub-pixel duplicate vertices, which
    # `_segments_cross` reports as self-intersection (see work/patch_limb2.py).
    EPS = 0.05

    def _unit(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1.0
        return dx / d, dy / d

    pts = [joints[0]]

    def push(p):
        if math.hypot(p[0] - pts[-1][0], p[1] - pts[-1][1]) > EPS:
            pts.append(p)

    for i in range(1, len(joints) - 1):
        a, k, b = joints[i - 1], joints[i], joints[i + 1]
        u, v = _unit(a, k), _unit(k, b)
        turn = math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])
        max_w = max(w for _, w in stations)
        root_dist = math.hypot(k[0] - a[0], k[1] - a[1])
        radius = max(1.15 * max_w + 6.0, 82.0)
        if abs(turn) > 1e-6:
            radius = min(radius, 0.85 * root_dist / math.tan(abs(turn) / 2))
            radius = max(radius, 1.15 * max_w + 6.0)
            setback = radius * math.tan(abs(turn) / 2)
            sign = math.copysign(1, turn)
            first = (k[0] - setback * u[0], k[1] - setback * u[1])
            center = (first[0] - sign * radius * u[1], first[1] + sign * radius * u[0])
            theta = math.atan2(u[1], u[0])
        else:
            first, center, theta, sign = k, None, None, 1.0
        n = max(3, int(round(10 * math.hypot(first[0] - pts[-1][0], first[1] - pts[-1][1]) / 60)))
        for j in range(1, n + 1):
            t = j / n
            push((pts[-1][0] + (first[0] - pts[-1][0]) * t,
                  pts[-1][1] + (first[1] - pts[-1][1]) * t))
        if center is not None:
            m = max(8, int(round(60 * abs(turn) / 1.2)))
            for j in range(1, m + 1):
                aa = theta + turn * (j / m)
                push((center[0] + sign * math.sin(aa) * radius,
                      center[1] - sign * math.cos(aa) * radius))
    pts = [p for k, p in enumerate(pts)
           if k == 0 or math.hypot(p[0] - pts[k - 1][0],
                                    p[1] - pts[k - 1][1]) > 0.05]
    last = joints[-1]
    n = max(4, int(round(10 * math.hypot(last[0] - pts[-1][0], last[1] - pts[-1][1]) / 60)))
    for j in range(1, n + 1):
        t = j / n
        push((pts[-1][0] + (last[0] - pts[-1][0]) * t,
              pts[-1][1] + (last[1] - pts[-1][1]) * t))
    if math.hypot(last[0] - pts[-1][0], last[1] - pts[-1][1]) > EPS:
        pts.append(last)

    lengths = [0.0]
    for p, q in zip(pts, pts[1:]):
        lengths.append(lengths[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    total = lengths[-1] or 1.0

    def width_at(f):
        for (f0, w0), (f1, w1) in zip(stations, stations[1:]):
            if f <= f1:
                t = 0.0 if f1 == f0 else max(0.0, min(1.0, (f - f0) / (f1 - f0)))
                return w0 + (w1 - w0) * t
        return stations[-1][1]

    edge_a, edge_b = [], []
    for i, p in enumerate(pts):
        q0, q1 = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        tx, ty = _unit(q0, q1)
        nx, ny = -ty, tx
        w = width_at(lengths[i] / total)
        edge_a.append(offset(p, nx * w, ny * w))
        edge_b.append(offset(p, -nx * w, -ny * w))

    rows = [('free_edge', tuple(full(*p) for p in edge_a), "the limb's outer contour"),
            ('free_edge', tuple(full(*p) for p in edge_b[::-1]), "the limb's inner contour")]

    if toe_len > 0.0:
        ax, ay = pts[-1]
        px, py = pts[-2]
        sx, sy = _unit((px, py), (ax, ay))
        ta = math.atan2(sy, sx) + math.radians(toe_turn)
        dx, dy = math.cos(ta), math.sin(ta)
        qx, qy = -dy, dx
        a0, b0 = edge_a[-1], edge_b[-1]
        mid = ((a0[0] + b0[0]) * .5, (a0[1] + b0[1]) * .5)
        tipt = (mid[0] + dx * toe_len, mid[1] + dy * toe_len)
        c1 = (mid[0] + dx * toe_len * .58 + qx * toe_w * 1.5,
              mid[1] + dy * toe_len * .58 + qy * toe_w * 1.5)
        c2 = (mid[0] + dx * toe_len * .58 - qx * toe_w * 1.5,
              mid[1] + dy * toe_len * .58 - qy * toe_w * 1.5)
        p1 = (tipt[0] + qx * toe_w, tipt[1] + qy * toe_w)
        p2 = (tipt[0] - qx * toe_w, tipt[1] - qy * toe_w)

        def _qbez(s, c, e, n=14):
            # t runs strictly inside (0,1): the endpoints are the cap corners, which the outline
            # already carries, so re-using them here is what produced the duplicate vertices.
            return [((1 - t) ** 2 * s[0] + 2 * (1 - t) * t * c[0] + t ** 2 * e[0],
                     (1 - t) ** 2 * s[1] + 2 * (1 - t) * t * c[1] + t ** 2 * e[1])
                    for t in (j / (n + 1) for j in range(1, n + 1))]

        foot = _qbez(a0, c1, p1) + [p1, p2] + _qbez(p2, c2, b0)
        outline = (tuple(full(*p) for p in edge_a)
                   + tuple(full(*p) for p in foot)
                   + tuple(full(*p) for p in edge_b[::-1]))
        rows.append(('free_edge', tuple(full(*p) for p in foot[:(len(foot) - 1) // 2]),
                     'instep to the toe'))
        rows.append(('free_edge', tuple(full(*p) for p in (p1, p2)), 'the toe face'))
        rows.append(('free_edge', tuple(full(*p) for p in foot[(len(foot) + 1) // 2:]),
                     'sole back to the heel'))
    else:
        outline = (tuple(full(*p) for p in edge_a)
                   + tuple(full(*p) for p in edge_b[::-1]))

    return planar(name, 'one limb swept from thigh through knee to ankle, foot at the end',
                  z, outline, rows=rows, fill=fill,
                  authored=tuple((f'joint_{i}', p) for i, p in enumerate(joints)))


def stocking(name, knee, exit, z, fill):
    # Verified geometry (work/limbgeom.py): straight thigh -> tangent arc at the knee -> straight
    # shank, all sampled by arc length; edges from one rule so no station can be thrown sideways.
    def _unit(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1.0
        return dx / d, dy / d

    root = mix(knee, HIP, .55)
    END_W = 22.0  # round 5's shank end width; the near limb's own profile is patch_limb's
    u, v = _unit(root, knee), _unit(knee, exit)
    turn = math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])
    # thigh -> calf -> ankle: the end stations narrow hard so the shank stops being a tube
    # (round 5 measured a constant 60 px band, cv 6.4%, `work/limbprofile.py`).
    stations = ((0.0, 37.0), (0.2, 33.0), (0.55, 31.0), (0.85, 25.0), (1.0, END_W))
    max_w = max(w for _, w in stations)
    radius = max(1.15 * max_w + 6.0, 82.0)
    if abs(turn) > 1e-6:
        root_dist = math.hypot(knee[0] - root[0], knee[1] - root[1])
        radius = min(radius, 0.85 * root_dist / math.tan(abs(turn) / 2))
        radius = max(radius, 1.15 * max_w + 6.0)
    setback = radius * math.tan(abs(turn) / 2) if abs(turn) > 1e-6 else 0.0
    sign = math.copysign(1, turn)
    first = (knee[0] - setback * u[0], knee[1] - setback * u[1])
    center = (first[0] - sign * radius * u[1], first[1] + sign * radius * u[0])
    theta = math.atan2(u[1], u[0])
    arc_end = (center[0] + sign * math.sin(theta + turn) * radius,
               center[1] - sign * math.cos(theta + turn) * radius)
    thigh_len = math.hypot(first[0] - root[0], first[1] - root[1])
    arc_len = abs(turn) * radius
    shank_len = math.hypot(exit[0] - arc_end[0], exit[1] - arc_end[1])
    total = thigh_len + arc_len + shank_len or 1.0

    pts = [root]
    n_thigh = max(2, int(round(14 * thigh_len / total)))
    for i in range(1, n_thigh + 1):
        t = i / n_thigh
        pts.append((root[0] + (first[0] - root[0]) * t, root[1] + (first[1] - root[1]) * t))
    n_arc = max(6, int(round(14 * arc_len / total)))
    for i in range(1, n_arc + 1):
        a = theta + turn * (i / n_arc)
        pts.append((center[0] + sign * math.sin(a) * radius,
                    center[1] - sign * math.cos(a) * radius))
    n_shank = max(4, int(round(14 * shank_len / total)))
    for i in range(1, n_shank + 1):
        t = i / n_shank
        pts.append((arc_end[0] + (exit[0] - arc_end[0]) * t,
                    arc_end[1] + (exit[1] - arc_end[1]) * t))

    lengths = [0.0]
    for p, q in zip(pts, pts[1:]):
        lengths.append(lengths[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    widths = [_lerp_range(stations, min(1.0, L / total)) for L in lengths]

    edge_a, edge_b = [], []
    for i, (p, w) in enumerate(zip(pts, widths)):
        q0, q1 = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        tx, ty = _unit(q0, q1)
        nx, ny = -ty, tx
        edge_a.append(offset(p, nx * w, ny * w))
        edge_b.append(offset(p, -nx * w, -ny * w))

    # The limb's own contour: a silhouette that met the field at dE 13 with no line had nothing
    # for the eye to stop at (REPORT.md 5c), so both long sides carry the free-edge class.
    outline = tuple(full(*p) for p in edge_a + edge_b[::-1])
    split = len(edge_a)
    return planar(name, 'a bent stocking swept from thigh over knee to shank',
                  z, outline,
                  rows=[('free_edge', outline[:split], "the limb's outer contour"),
                        ('free_edge', outline[split:], "the limb's inner contour")],
                  fill=fill,
                  authored=(('thigh_root', root), ('knee', knee), ('shank_axis_end', exit)))
def _lowest_v(poly, x):
    """Lowest plane-v where the vertical line at x crosses a polygon (None if it misses)."""
    vs = []
    n = len(poly)
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i - 1], poly[i]
        if (x0 <= x < x1) or (x1 <= x < x0):
            vs.append(y0 + (x - x0) / (x1 - x0) * (y1 - y0))
    return min(vs) if len(vs) >= 2 else None


def _with_visible_hem(parts, width, min_ny=0.30):
    """Attach one trim to the skirt's visible lower edge, split between the fills owning it."""
    names = ('A-skirt-front', 'A-skirt-teal')
    polys = {n: [(p.u, p.v) for p in parts[n].component().outline] for n in names}
    xs = [p[0] for poly in polys.values() for p in poly]
    x0, x1 = min(xs), max(xs)
    step = 0.5
    env = []                       # (x, v, owner), left to right
    x = x0 + 0.25
    while x < x1:
        best = None
        for n in names:
            v = _lowest_v(polys[n], x)
            if v is not None and (best is None or v < best[1]):
                best = (x, v, n)
        if best:
            env.append(best)
        x += step
    if len(env) < 8:
        raise ValueError('skirt lower envelope not found')

    # Keep the run whose outward normal points down the page.  The envelope climbs both
    # flanks, and a trim that follows it up would read as a band around the hip.
    keep = []
    for i in range(len(env)):
        a = env[max(i - 2, 0)]
        b = env[min(i + 2, len(env) - 1)]
        dx = (b[0] - a[0]) or 1e-9
        slope = ((a[1] - b[1]) / dx)          # image-y slope: v falls as y rises
        ny = 1.0 / math.sqrt(1.0 + slope * slope)
        keep.append(ny >= min_ny)
    best_lo, best_len, cur_lo = 0, 0, None
    for i, k in enumerate(keep + [False]):
        if k and cur_lo is None:
            cur_lo = i
        elif not k and cur_lo is not None:
            if i - cur_lo > best_len:
                best_lo, best_len = cur_lo, i - cur_lo
            cur_lo = None
    run = env[best_lo:best_lo + best_len]
    if best_len < 8:
        raise ValueError('no down-facing run along the skirt')

    # Split the run into contiguous pieces by owning fill.
    pieces, cur = [], [run[0]]
    for item in run[1:]:
        if item[2] == cur[-1][2]:
            cur.append(item)
        else:
            pieces.append(cur)
            cur = [item]
    pieces.append(cur)

    out = dict(parts)
    for piece in pieces:
        if len(piece) < 6:
            continue
        owner = piece[-1][2]
        pts = []
        for i, (x, v, _n) in enumerate(piece):
            a = piece[max(i - 2, 0)]
            b = piece[min(i + 2, len(piece) - 1)]
            dx = (b[0] - a[0]) or 1e-9
            slope = ((a[1] - b[1]) / dx)
            L = math.sqrt(1.0 + slope * slope)
            inx, inv = slope / L, -1.0 / L      # inward: up the page, into the cloth
            pts.append(Point(x + inx * width / 2.0, v + inv * width / 2.0))
        edge = ClothEdge('hem', tuple(pts), owner,
                         "the skirt's lower edge carries a heavy trim along its own outline")
        out[owner] = dataclasses.replace(parts[owner], edges=parts[owner].edges + (edge,))
    return out


def _lerp_range(stations, f):
    """Value at route fraction f from (f, value) stations, linear between them."""
    for (f0, v0), (f1, v1) in zip(stations, stations[1:]):
        if f0 <= f <= f1:
            k = (f - f0) / (f1 - f0) if f1 > f0 else 0.0
            return v0 + (v1 - v0) * k
    return stations[-1][1]


import os as _r9c_os


def _r9c_env(name, default):
    return float(_r9c_os.environ.get(name, default))


R9C_NTOE = (_r9c_env("R9C_NTOEX", 598.0), _r9c_env("R9C_NTOEY", 1206.0))
R9C_FTOE = (_r9c_env("R9C_FTOEX", 652.0), _r9c_env("R9C_FTOEY", 1214.0))
# f: 0 at the thigh, 1 at the toe's end. The last joint is nearly HORIZONTAL on purpose: the wind
# measures width perpendicular to the centreline, so a near-horizontal last segment gives a
# vertical toe face and a flat sole -- a foot. Measured in toejoint.py: with the toe below the
# ankle instead, the end face is perpendicular to a steep axis and the foot reads as a tassel (the
# third blind read's word for it). The width then tapers BELOW the ankle and widens into the box,
# which is the whole difference between a foot and a bar.
R9C_STATIONS_NEAR = ((0.0, 37.0), (0.14, 33.0), (0.34, 35.0), (0.60, 27.0),
                     (0.74, 18.0), (0.86, 16.0), (0.94, 20.0), (1.0, 20.0))
R9C_STATIONS_FAR = ((0.0, 35.0), (0.20, 32.0), (0.55, 29.0), (0.72, 22.0),
                    (0.84, 17.0), (0.94, 20.0), (1.0, 20.0))

import os as _r9f_os


def _r9f_env(name, default):
    return float(_r9f_os.environ.get(name, default))


R9F_TOE = _r9f_env("R9F_TOE", 26.0)
R9F_HEEL = _r9f_env("R9F_HEEL", 16.0)
R9F_H = _r9f_env("R9F_H", 26.0)
R9F_Z = _r9f_env("R9F_Z", .220)
R9F_ZF = _r9f_env("R9F_ZF", .208)
# Both feet one shoe tone, and NOT the limb's own colour: measured on c9w, a far foot filled near
# the far limb's tone read as detached from it. #25405c is the navy this palette already uses for
# cuffs; pick_far.py's anchors show it clear of skin, the two stocking tones, the stone and the
# field.
R9F_FILL = _r9f_os.environ.get("R9F_FILL", "#25405c")


def _r9f_band(part, band=26.0):
    """The lowest band of the limb's outline, in image pixels: the stretch a sole lies on."""
    pts = [(p.u, HEIGHT - p.v) for p in part.outline]
    ys = [p[1] for p in pts]
    floor_y = max(ys)
    keep = [p for p in pts if floor_y - band <= p[1] <= floor_y + 1.0]
    return keep or pts[-2:]


def _r9f_foot(name, intent, z, part, fill):
    """A foot whose sole is LEVEL and whose heel sits behind the ankle.

    The axis is measured from the limb's own lowest band, not chosen. A previous attempt placed a
    shoe by guessed heel and toe points; its sole ran across the limb and read as a dark band.
    """
    band = _r9f_band(part)
    x0 = min(p[0] for p in band)
    x1 = max(p[0] for p in band)
    y0 = max(p[1] for p in band)
    mid = (x0 + x1) * .5
    if x1 - x0 < 12.0:                      # a band too narrow to sit on: widen it to a foot
        x0, x1 = mid - 14.0, mid + 14.0
    toe = (x0 - R9F_TOE, y0 - 3.0)           # the toe runs past the limb's end, covering its tip
    heel = (x1 + R9F_HEEL, y0 - 2.0)         # the heel sits behind it
    sole = catmull([toe, (mid, y0 + 5.0), heel], steps=6, closed=False)
    sole = [(p.u, HEIGHT - p.v) for p in sole]     # catmull takes image y, returns plane v
    # The top of the foot is a low arc over the ankle, dropping to a rounded toe box: measured on
    # c9v, three straight top points made the foot read as a slab rather than a foot.
    heel_up = (heel[0] - 1.0, heel[1] - R9F_H * .50)
    instep = (mid + 7.0, y0 - R9F_H * .92)
    vamp = (mid - R9F_TOE * .52, y0 - R9F_H * .72)
    toe_top = (toe[0] + R9F_TOE * .26, y0 - R9F_H * .46)
    toe_up = (toe[0] + 1.5, y0 - R9F_H * .16)
    outline = tuple(sole) + (heel_up, instep, vamp, toe_top, toe_up)
    return planar(name, intent, z, tuple(full(*p) for p in outline),
                  rows=[('silhouette', tuple(full(*p) for p in sole),
                         'the sole: level, from toe to heel')],
                  fill=fill)


def _r9f_feet(parts):
    """Add one foot per limb; the limbs pass through untouched (the foot covers their ends)."""
    out = dict(parts)
    for limb_name, shoe_name, z, fill, intent in (
            ('A-leg-near', 'A-foot-near', R9F_Z, R9F_FILL,
             'her shoe: level sole, heel behind the ankle'),
            ('A-leg-far', 'A-foot-far', R9F_ZF, R9F_FILL,
             'her far shoe, set a little further back')):
        if limb_name in out:
            out[shoe_name] = _r9f_foot(shoe_name, intent, z, out[limb_name], fill)
    return out

def lower_parts():
    """The lower body: sole lines and feet, both derived from the limbs' own outlines."""
    return _r9f_feet(_r9e_soles(_r9e_lower_parts()))


def _r9e_soles(parts):
    out = dict(parts)
    for limb_name in ('A-leg-near', 'A-leg-far'):
        if limb_name in out:
            out[limb_name] = _r9e_sole(out[limb_name], R9E_LEN)
    return out


def _r9e_lower_parts():
    k, f, h = SKIRT_NEAR_KNEE, SKIRT_FAR_KNEE, HIP
    belt = LAYOUT['waist_band']
    left, right = belt[-1], belt[3]
    # Keep the stocking's cap clear of the hem, and keep the deeper fold
    # behind it separate from the lit cloth over the near thigh.
    far = (mix(f, h, .36), offset(h, 35, -49), offset(h, 14, 48),
           offset(mix(f, h, .56), 0, 49), offset(f, 86, 2),
           offset(f, 68, -15), offset(f, 51, -26), offset(f, 54, -42),
           offset(f, 74, -51), offset(f, 92, -53))
    near = (offset(left, -24, -14), offset(right, 8, -15), offset(h, 79, -41),
            offset(h, 66, 29), offset(h, -24, 72),
            offset(mix(k, h, .54), 0, 55), offset(mix(k, h, .30), 0, 49),
            offset(k, 84, 57), offset(k, 64, 48), offset(k, 51, 27),
            offset(k, 44, 3), offset(k, 45, -15), offset(k, 62, -24),
            offset(k, 84, -24), offset(mix(k, h, .33), 0, -40))
    # Share the outline around the knee exactly. The two values split along
    # a descending fold from the waist, not along a rim around the stocking.
    apron = (near[0], (747., 674.), (738., 724.), (720., 762.),
             (677., 798.), (628., 827.), near[5], *near[6:])
    return _with_visible_hem({
        'A-leg-far': limb('A-leg-far',
            (mix(LEG_FAR_KNEE, HIP, .55), (540,890), (720,1190), R9C_FTOE),
            .200, '#7f95b5', R9C_STATIONS_FAR,
            toe_len=0.0, toe_turn=0.0, toe_w=13.0),
        'A-leg-near': limb('A-leg-near',
            (mix(LEG_NEAR_KNEE, HIP, .55), (620,870), (660,1180), R9C_NTOE),
            .217, '#f2e3d3', R9C_STATIONS_NEAR,
            toe_len=0.0, toe_turn=0.0, toe_w=13.0),
        'A-fold-shadow': profile('A-fold-shadow', 'far skirt hem over the far thigh',
                                 .213, far, '#648080'),
        'A-skirt-teal': profile('A-skirt-teal', 'cloth turning under the thigh toward the loaded hip',
                                .240, near, '#94b2a4'),
        'A-skirt-front': profile('A-skirt-front', 'the lit face of the skirt draping from the waist',
                                 .262, apron, '#bcd4c2'),
    }, LINE_POLICY['hem'][1])


def fold_marks():
    # Let two soft creases descend from the gathers and turn toward the knee.
    # Their tips stop within the lit cloth instead of drawing a second hem.
    folds = (((632., 700.), (620., 725.), (580., 752.), (530., 765.)),
             ((689., 699.), (679., 742.), (659., 765.), (622., 784.)))
    return [(f'A-skirt-load-fold-{i}', 'A-skirt-front', 'fold_edge',
             flat_mark(catmull(points, steps=10, closed=False), .265), '#869f94')
            for i, points in enumerate(folds, 1)]


import os as _r9_os


def _r9_env(name, default):
    return float(_r9_os.environ.get(name, default))


# Round 9: four corners of a bounded stone, none of them the crop. The hip's station is on the
# top edge, so the weight sits on the object rather than on a horizon.
R9_X0, R9_Y0 = _r9_env("R9_X0", 566.0), _r9_env("R9_Y0", 890.0)
R9_XH, R9_YH = _r9_env("R9_XH", 730.0), _r9_env("R9_YH", 884.0)
R9_X2, R9_Y2 = _r9_env("R9_X2", 986.0), _r9_env("R9_Y2", 872.0)
R9_YB = _r9_env("R9_YB", 1240.0)
R9_DEPTH = _r9_env("R9_DEPTH", 26.0)
R9_Z = _r9_env("R9_Z", .180)
# Where the palm braces. PINNED to the value round 8 produced, not read off the lip: measured on
# c9b, moving the lip moved the hand and the whole arm with it (1989 px changed above y=795,
# where the braced arm is). The hand is the thing this slice must keep, so the stone comes to it.
R9_PALM_X, R9_PALM_Y = _r9_env("R9_PALM_X", 816.75), _r9_env("R9_PALM_Y", 850.75)
# The lip's shape, left to right: a stone's top is uneven, the hip's station is its low point,
# and the station under the palm passes just below the palm's own underside (ry 22).
R9_STATIONS = ((R9_X0, R9_Y0), (664.0, R9_YH - 3.0), (R9_XH, R9_YH),
               (R9_PALM_X, R9_PALM_Y + 21.0), (R9_X2, R9_Y2))


def stone_lip():
    """Top of the front face; one edge shared by cap, face and palm placement."""
    # An uneven top, sampled the same way every other authored curve here is. `catmull` takes
    # image pixels and returns plane points (v = HEIGHT - y), so read the y back out: the rest of
    # pose_support works in image coordinates like every other landmark in this file.
    return tuple((p.u, HEIGHT - p.v) for p in catmull(R9_STATIONS, steps=7, closed=False))


def _r9_lip_y(x):
    """The lip's y at x: the one place both the cap and the palm read the top edge from."""
    lip = stone_lip()
    for a, b in zip(lip, lip[1:]):
        if a[0] <= x <= b[0] and b[0] > a[0]:
            return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
    return lip[0][1] if x < lip[0][0] else lip[-1][1]


def _r9_poly(points):
    return tuple(full(*p) for p in points)


def pose_support():
    lip = stone_lip()
    # CAP: a band between the lip and a rear edge just above it -- a ledge seen nearly edge-on.
    back = tuple((p[0], p[1] - R9_DEPTH * (1.0 - 0.30 * i / len(lip)))
                 for i, p in enumerate(lip))
    cap = back + ((lip[-1][0] + 5.0, lip[-1][1] - 1.0), (lip[-1][0] + 5.0, lip[-1][1] + 2.0),
                  (lip[0][0] - 5.0, lip[0][1] + 2.0), (lip[0][0] - 5.0, lip[0][1] - 1.0))
    # FRONT: one ordered traversal -- lip left to right, down the right wall, along a cut foot,
    # up the left wall, then closed back to the lip. Both walls lean and both foot corners are
    # cut, so the silhouette is not a rectangle: measured on c9b, four straight walls read as a
    # crate rather than as a stone.
    right_wall = ((R9_X2 + 4.0, R9_Y2 + 70.0), (R9_X2 + 12.0, R9_Y2 + 190.0),
                  (R9_X2 - 4.0, R9_YB - 74.0), (R9_X2 - 30.0, R9_YB - 6.0))
    foot = ((R9_X2 - 122.0, R9_YB + 12.0), (R9_X0 + 74.0, R9_YB - 6.0))
    left_wall = ((R9_X0 - 18.0, R9_YB - 132.0), (R9_X0 - 30.0, R9_Y0 + 148.0))
    face = lip + right_wall + foot + left_wall
    # The contact shadow goes on the FACE, just under the lip, where it is visible: measured on
    # c9f, the same band placed above the lip had 0 px drawn - the skirt covers it - so the palm
    # braced against an unshadowed edge.
    shade = tuple((p[0], p[1] + 3.0) for p in lip[2:13]) +         tuple((p[0], p[1] + 20.0) for p in lip[12:1:-1])
    facet = (offset(lip[5], 12, 40), offset(lip[9], 26, 58),
             offset(lip[8], 14, 120), offset(lip[5], 0, 176))
    return {
        'A-seat-cap': planar('A-seat-cap', 'the stone top: the ledge the hip sits on and the palm '
                             'braces against', R9_Z, _r9_poly(cap),
                             rows=[('silhouette', _r9_poly(lip[::-1]),
                                    'the top edge the weight rests on')],
                             fill='#b4b6a0'),
        'A-seat-front': planar('A-seat-front', 'the stone face dropping from that lip to a foot '
                               'inside the frame', R9_Z + .001, _r9_poly(face),
                               rows=[('silhouette',
                                      _r9_poly((lip[-1],) + right_wall),
                                      'the stone outside, turning down past the fracture'),
                                     ('silhouette',
                                      _r9_poly((lip[0],) + left_wall[::-1]),
                                      'the stone outside at its left end')],
                               fill='#838e83'),
        'A-seat-contact': profile('A-seat-contact', 'contact shadow on the stone top',
                                  R9_Z + .002, shade, '#697974'),
        'A-seat-facet': profile('A-seat-facet', 'a fracture on the stone face', R9_Z + .002,
                                facet, '#939e8f'),
        # Round 9e: one heel per limb, when R9E_HEEL > 0. Just in front of the limb, behind the hand.
        **_r9e_heel_parts(),
    }


def palm_station():
    # The brace is a fixed landmark of the figure, not a sample of the stone: round 9 measured
    # that reading it off the lip moved the hand and the arm with it.
    return (R9_PALM_X, R9_PALM_Y)


def arm_parts():
    L = LAYOUT
    px, py = palm_station()
    wrist = (px - 1, py - 15)
    cuff = (860.0, 556.0)  # inherited attachment
    arm_route = (cuff, offset(mix(cuff, wrist, .57), 30, 0), wrist)
    surface = _strip(arm_route, lambda t: 31.0 - 13.0 * t ** 1.6, lambda t: 0.29)
    arm = SheetPart(name="A-arm", intent="her left arm slanting from the viewer-right cuff, "
                                          "bending into the braced wrist",
                    front_fill=SKIN, back_fill=SKIN_SHADE,
                    grid=surface.grid(samples=30, cols=3), anchors={},
                    authored=tuple((f"arm_{i}", p) for i, p in enumerate(arm_route)))
    far_surface = _strip(L["far_arm_route"], lambda t: 24.0 - 9.0 * t,
                         lambda t: 0.49 - 0.24 * t)
    far_arm = SheetPart(name="A-far-arm", intent="her right arm attached to the viewer-left "
                                                   "cuff and passing behind the skirt",
                        front_fill=SKIN, back_fill=SKIN_SHADE,
                        grid=far_surface.grid(samples=26, cols=3), anchors={},
                        authored=tuple((f"far_arm_{i}", p)
                                       for i, p in enumerate(L["far_arm_route"])))
    palm_shape = ellipse(px, py, 17, 22, -22)
    palm = planar("A-hand", "the braced palm resting across the stone lip", 0.295,
                  palm_shape, rows=[("contact", palm_shape, "the palm's own edge")],
                  fill=SKIN, authored=(("wrist", wrist), ("brace", (px, py))))
    thumb_shape = ellipse(px - 20, py + 12, 15, 5.5, -24)
    thumb = planar("A-thumb", "the thumb separated from the palm's near side", 0.307,
                   thumb_shape, rows=[("free_edge", thumb_shape, "the thumb's free edge")],
                   fill=SKIN, authored=(("brace_side", (px - 20, py + 12)),))
    parts = {"A-arm": arm, "A-far-arm": far_arm, "A-hand": palm, "A-thumb": thumb}
    ox, oy = px - 6, py + 19
    sx, sy = 9.0, -2.7
    frx, fry = 5.8, 13.0
    for i in range(4):
        # Four overlapping capsules share the palm root but retain four outlined tips.  Their
        # centres and lengths derive from one origin/step/radius relation, not a station table.
        name = f"A-finger-{i + 1}"
        shape = ellipse(ox + sx * i, oy + sy * i, frx - 0.45 * i,
                        fry - 1.2 * i, -28.0 + 2.0 * i)
        parts[name] = planar(name, f"visible finger {i + 1}, rooted in the palm", 0.304 + i * 0.0005,
                             shape, rows=[("free_edge", shape, "the finger's separable edge")],
                             fill=SKIN, authored=(("finger_index", float(i)),))
    marks = [("A-arm-edge-front", "A-arm", "contact", surface.edge(0, 1, 1.0, 50), FOLD_INK),
             ("A-arm-edge-back", "A-arm", "contact", surface.edge(0, 1, -1.0, 50), FOLD_INK),
             ("A-far-arm-edge-front", "A-far-arm", "contact",
              far_surface.edge(0, 1, 1.0, 50), FOLD_INK),
             ("A-far-arm-edge-back", "A-far-arm", "contact",
              far_surface.edge(0, 1, -1.0, 50), FOLD_INK)]
    return parts, marks


# ---- the assembly ------------------------------------------------------------------

def build():
    parts = {}
    waist, waist_marks = waist_parts()
    parts.update(waist)
    parts.update(lower_parts())
    parts.update(pose_support())
    inherited_parts, inherited_marks, meta = inherited()
    # The reference's puff sleeves are cream and the blue at the shoulders is hair.  The
    # inherited sleeve geometry is untouched; only its fill is re-read here, so
    # A-cloth-v8 keeps its own bytes and this figure carries the corrected reading.
    for name_ in ("A-left-sleeve", "A-right-sleeve"):
        if name_ in inherited_parts:
            inherited_parts[name_] = dataclasses.replace(inherited_parts[name_], fill=CREAM)
    for name_ in ("A-left-cuff", "A-right-cuff"):
        if name_ in inherited_parts:
            inherited_parts[name_] = dataclasses.replace(inherited_parts[name_], fill=CUFF_NAVY)
    # Two inherited parts are dropped here, and the reason is geometric, not aesthetic:
    # `A-head-face` ends its jaw at image y 442 (the crop's own chin), 58 px below where
    # the full figure's chin sits, so it drew a second jaw line across the neck; and
    # `A-hair-sheet` crosses in front of what is chest in this frame, which at crop scale
    # was "in front of the face".  Both are replaced by parts authored for this frame.
    torso = ("A-bodice-upper", "A-derived-waist-band", "A-bodice-continuation",
             "A-left-sleeve", "A-left-cuff", "A-right-sleeve", "A-right-cuff", "A-bow-ribbon")
    # TORSO_ABOUT_XY is an IMAGE-pixel landmark, and the torso parts are authored in the
    # crop's plane; converting it with HEIGHT moved the whole torso group down by
    # R8_CANVAS-1024 px (measured on tall1: the bow landed on the lap).
    _pcx, _py = TORSO_ABOUT_XY[0], 1024.0 - TORSO_ABOUT_XY[1]
    for part_name in torso:
        if part_name not in inherited_parts:
            continue
        part_ = inherited_parts[part_name]
        inherited_parts[part_name] = (scale_sheet(part_, TORSO_SCALE, _pcx, _py,
                                                  TORSO_ABOUT_XY[1])
                                      if isinstance(part_, SheetPart)
                                      else scale_planar(part_, TORSO_SCALE, _pcx, _py))
    # The bow is a principal shape in the reference and it alone may grow: scaling the whole
    # torso group was rejected because it moved the bow against the collar, so the scale is
    # applied to the bow about its own centre and to nothing else.
    if "A-bow-ribbon" in inherited_parts:
        bow_part = inherited_parts["A-bow-ribbon"]
        grid = bow_part.grid
        k = BOW_SCALE
        cx = sum(p[0] for row in grid for p in row) / sum(len(row) for row in grid)
        cy = sum(p[1] for row in grid for p in row) / sum(len(row) for row in grid)
        inherited_parts["A-bow-ribbon"] = dataclasses.replace(
            bow_part, grid=tuple(tuple((cx + (p[0] - cx) * k, cy + (p[1] - cy) * k, p[2])
                                       for p in row) for row in grid))
    for dropped in ("A-head-face", "A-hair-sheet", "A-collar-left", "A-collar-right"):
        inherited_parts.pop(dropped, None)
    # Preserve blouse continuity above the band, not the old crop's cream slab below it.
    key = "A-bodice-continuation"
    inherited_parts[key] = bodice_to_waist(inherited_parts[key])
    # These are tonal subdivisions of one blouse, not separate objects.  Their inherited
    # perimeters made a polygon mesh across the torso; keep the fills and omit the seams.
    same_garment = {"A-bodice-upper", "A-bodice-continuation", "A-derived-waist-band"}
    for part_name in same_garment:
        part_ = inherited_parts.get(part_name)
        if isinstance(part_, PlanarPart):
            inherited_parts[part_name] = dataclasses.replace(part_, edges=())
    _dv = float(HEIGHT) - 1024.0
    inherited_marks = [m for m in inherited_marks
                       if m[1] not in ("A-head-face", "A-hair-sheet",
                                       "A-collar-left", "A-collar-right")
                       and m[1] not in same_garment]
    if _dv:
        inherited_marks = [(n, o, c,
                             tuple((p[0], p[1] + _dv, p[2]) for p in pts), i)
                            for n, o, c, pts, i in inherited_marks]
    parts.update(_r8_translate(inherited_parts))
    parts.update(hat_parts())
    parts.update(shadow_parts())
    parts.update(head_parts())
    eyes = eye_parts()
    lash_marks = eyes.pop("_lash_marks")
    parts.update(eyes)
    hair, hair_marks = hair_parts()
    parts.update(hair)
    arm, arm_marks = arm_parts()
    parts.update(arm)
    marks = (list(inherited_marks) + list(hair_marks) + list(arm_marks)
             + list(fold_marks()) + list(lash_marks) + list(waist_marks)
             + [nose_mark()])
    return dict(parts=parts, sheet_marks=tuple(marks), field=tuple(field()), meta=meta)


OBJECTS = {
    "hat-brim": (["A-hat-brim-under", "A-hat-brim-top"],
                 "the wide brim: teal underside near the camera, navy top face beyond"),
    "hat-crown": (["A-hat-crown"], "the crown standing on the brim"),
    "hat-shadow": (["A-shadow-fringe"],
                   "the brim's shadow on the fringe, along the junction between them"),
    "hat-puff-top": (["A-hat-puff-top"], "the pink cluster at the crown's back"),
    "hat-puff-right": (["A-hat-puff-right"], "the pink cluster on the brim's right"),
    "hair-back": (["A-hair-back"], "the hair mass behind the head"),
    "hair-bangs": (["A-hair-bangs"], "the fringe over the forehead"),
    "hair-falls": (["A-hair-fall-left", "A-hair-fall-right",
                    "A-hair-fall-left-shade", "A-hair-fall-right-shade"],
                   "the outer falls: closed curtains, each lit on the outside and shaded "
                   "along its inner turn"),
    "hair-locks": (["A-hair-lock-left", "A-hair-lock-right"],
                   "the thin locks in front of each shoulder"),
    "hair-streamer": (["A-hair-streamer"],
                      "the thin lock sweeping out to her left, hooking at the end"),
    "hair-curl": (["A-hair-curl-left"], "the curl the shorter fall ends in"),
    "face": (["A-face"], "the face field"),
    "neck": (["A-neck", "A-neck-hollow", "A-visible-neck-skin"],
             "the neck between chin and collar, and the hollow of the collar's opening"),
    "eye-left": (["A-eye-left", "A-iris-left", "A-iris-deep-left", "A-pupil-left",
                  "A-glint-left"],
                 "the left eye: sclera, iris, its shade, pupil, catchlight, lash and lid"),
    "eye-right": (["A-eye-right", "A-iris-right", "A-iris-deep-right", "A-pupil-right",
                   "A-glint-right"],
                  "the right eye: sclera, iris, its shade, pupil, catchlight, lash and lid"),
    "brows": (["A-brow-left", "A-brow-right"], "the eyebrows"),
    "mouth": (["A-mouth"], "the mouth"),
    "collar": (["A-collar-left", "A-collar-right"],
               "the sailor collar: two leaves cut for this frame's neck opening"),
    "bodice": (["A-bodice-upper", "A-derived-waist-band", "A-bodice-continuation"],
               "the cream blouse, inherited"),
    "waist": (["A-waist-band"], "the gathered band at the waist, laid over the blouse"),
    "bodice-sides": (["A-bodice-side-left", "A-bodice-side-right"],
                     "the blouse's own sides, from shoulder to waist"),
    "left-sleeve": (["A-left-sleeve", "A-left-cuff"], "one puff sleeve and its navy cuff"),
    "right-sleeve": (["A-right-sleeve", "A-right-cuff"], "the other puff sleeve and cuff"),
    "chest-bow": (["A-bow-ribbon"], "the magenta bow on the collar's V, inherited"),
    "arm-left": (["A-arm"], "her left arm out of the viewer-right cuff"),
    "arm-right": (["A-far-arm"], "her right arm from the viewer-left cuff behind the skirt"),
    "hand-left": (["A-hand", "A-thumb", "A-finger-1", "A-finger-2", "A-finger-3",
                   "A-finger-4"],
                  "her visible left hand: palm, thumb and four separately outlined fingers"),
    "skirt-front": (["A-skirt-front"], "the cream skirt over her knees"),
    "skirt-folds": (["A-fold-shadow"], "the rear hem behind the near lap"),
    "skirt-teal": (["A-skirt-teal"], "one skirt turning from the lifted knee to the seated hip"),
    "stockings": (["A-leg-far", "A-leg-near"],
                  "the folded legs emerging below the curved hem"),
    "shoes": (["A-foot-far", "A-foot-near"],
              "two independently constructed dark shoes at the stocking ends"),
    "bank-stone": (["A-seat-cap", "A-seat-front", "A-seat-contact", "A-seat-facet"],
                   "a stone with one lip bearing hip and palm"),
}


def declared_parts() -> set:
    return {part for parts, _why in OBJECTS.values() for part in parts}
