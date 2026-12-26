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

from . import hat, ribbon
from ..lines import Occluders, visible_runs_of_mark
from ..parts import bodice, collar, hair, head, skin, sleeve
from ..parts.frames import (ClothEdge, PartFrame, PlanarPart, SheetPart, StripSurface,
                           plain_geometry)

WIDTH, HEIGHT = 1024, 1024
CAMERA = Camera()

# The crop is image pixels (500,320)-(900,800) at 1:1, and the crop's plane is y-up with
# HEIGHT 480, so the same point in this frame is the crop's plane point plus this shift.
CROP_SHIFT = (500.0, 224.0)

# ---- palette: inherited values are the A-cloth-v8 ones, unchanged -------------------
BACKGROUND_SKY = "#c6d8dc"
HAT_NAVY = "#33405c"
HAT_CROWN = "#3a4a68"
HAT_UNDER = "#262f45"
BRIM_TEAL = "#569cae"
BRIM_TEAL_DARK = "#437c8c"
HAIR_LIT = "#3e73a5"
HAIR_SHADE = "#2f5f92"
IRIS_BLUE = "#416cb0"  # Cool upper pigment under the lash, above the rose return.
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
# Dye reaches the reverse of the ribbon. Reserve the dark tone for seams.
BOW_REVERSE = "#c44872"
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


def catmull(landmarks, steps=12, closed=True):
    """A smooth closed/open route through landmarks given in image pixels."""
    from ..parts import families as fam
    pairs = [(float(x), float(HEIGHT - y)) for x, y in landmarks]
    if closed:
        pts = fam._catmull_open(tuple(pairs) + (pairs[0],), steps)
    else:
        pts = fam._catmull_open(tuple(pairs), steps)
    return tuple(Point(float(u), float(v)) for u, v in pts)


# Four successive layers rise from the lash to the crown, beneath the
# free temple curl. Equal depth steps keep each bank behind its neighbour.
LASH_Z, CURL_Z = .380, .404
BROW_STEP = (CURL_Z-LASH_Z)/5


def fringe(anchors, teeth=5, depth=(232.0, 268.0), arc_samples=10):
    """Five asymmetric locks between the temples, parted above the far brow."""
    if teeth != 5:
        raise ValueError("This haircut has one far lock and four swept locks")
    left, apex, right, low = anchors
    # The fringe parts above the far orbit. A broad central fan and a
    # smaller temple fan drift in opposite directions from that part.
    from ..parts import families as fam
    shallow, deepest = depth
    span = right[0]-left[0]
    part = lerp2(left,apex,.69)
    part = (part[0],lerp2(apex,low,.34)[1])
    far = (part[0]-.066*span, shallow+.47*(deepest-shallow))
    # Each bundle is a curved blade with a shared root at each cleft.
    # Narrow tips follow the falling tangent instead of mirroring the roots.
    def blade(root,tip,next_root,drift):
        def bank(start,end,bow):
            dx,dy = end[0]-start[0],end[1]-start[1]
            return fam._bezier(start,(start[0]+dx*.14-bow,start[1]+dy*.52),
                               (end[0]-dx*.43-bow,end[1]-dy*.08),end,14)
        return bank(root,tip,drift)[:-1]+bank(next_root,tip,drift)[::-1]
    lower = list(blade(left,far,part,-span*.021))
    # Successive clefts open unevenly as the hair wraps around the brow.
    bridge,_,_,radius,yaw = facial_axis()
    roll = math.radians(LAYOUT["eye_roll"])
    # Project the brow shelf with the orbits. Long strands end just below
    # the brow and clefts get shallower toward the near temple.
    # The fringe follows the brow shelf, shallower than the nose bridge.
    shelf = skull_point(0,0,.30)
    bridge = (bridge[0],shelf[1])
    reach = math.dist(bridge,orbit(1))
    def brow(t, rise):
        run = t*reach
        return (bridge[0]+run*math.cos(roll),bridge[1]+run*math.sin(roll)-rise*radius)
    # Let the centre fan fall with the lowered gaze. Retain the outer tip.
    tips = (brow(.18,.36),brow(1.04,.31),brow(1.38,.36),
            (lerp2(apex,right,.79)[0],shallow))
    # Build the partings in comb coordinates. A common shear curves
    # both banks of a cleft together without exchanging their order.
    def drift(y):
        return .46*radius*((y-part[1])/radius)**2
    def comb(p):
        return (p[0]-drift(p[1]),p[1])
    roots = [part]
    for i,(a,b) in enumerate(zip(tips,tips[1:])):
        x,y = lerp2(comb(a),comb(b),.28)
        # Split the swept pair close to the part so the narrow opening
        # widens along the fall without shifting either brow tip.
        roots.append((x,lerp2(part,(x,y),(.42,.14,.83)[i])[1]))
    # Let the broad outer blade end halfway down the fall so the moving
    # underlayer carries the sweep to the brow. Preserve both partings.
    run,base = comb(tips[1])
    end = (base+max(roots[1][1],roots[2][1]))/2
    tips = (tips[0],(run+drift(end),end),*tips[2:])
    # The final parting opens directly onto the hanging temple lock.
    # Its inner bank ends at the last brow tip, not at a second cleft.
    for i,tip in enumerate(tips):
        banks = [(roots[i],comb(tip))]
        if i+1 < len(roots):
            banks.append((comb(tip),roots[i+1]))
        for start,end in banks:
            for k in range(1,15):
                x,y = lerp2(start,end,k/14)
                lower.append((x+drift(y),y))
    # Continue the crown over the near temple. A broad bank bends
    # down to the shoulder, then its inside edge curls up past the ear.
    # The mass compressed by the hat follows the tangent to its front.
    # Express the crest in the hat frame. The free end follows the shoulder.
    angle = math.radians(LAYOUT["hat_roll"])
    r = LAYOUT["hat_radius"]
    x,y = LAYOUT["hat_center"]
    def bank(run, fall):
        u = r*run
        v = r*(fall-math.cos(math.radians(LAYOUT["hat_tilt"])))
        return (x+u*math.cos(angle)-v*math.sin(angle),
                y+u*math.sin(angle)+v*math.cos(angle))
    peak = bank(-.32,.07)
    start = bank(0,.025)
    top = fam._bezier(left, (left[0]+.09*span,peak[1]),bank(-.43,.07),peak,arc_samples)
    crown = fam._bezier(peak,bank(-.21,.07),bank(-.10,.025),start,arc_samples)
    cheek = head_ring()[-1]
    centre, width, turn = chest()
    shoulder = (centre[0]+width*math.cos(turn), centre[1]-.22*width*math.sin(turn))
    end = lerp2(cheek, shoulder, .90)
    radius = LAYOUT["head_radius"]
    outer = fam._bezier(start, bank(.26,.025),
                        (end[0]+radius,end[1]-1.55*radius), end, 28)
    inner = fam._bezier(end, (end[0]-.46*radius,end[1]-.36*radius),
                        (cheek[0],cheek[1]), tips[-1], 18)
    # The temple fall begins at the brim, beneath the last brow lock.
    # Its root spans the chord between the hat and the brow tip.
    temple = list(outer)+list(inner[1:])
    # The last lock follows the outer arc halfway to the shoulder,
    # then folds back toward the cheek, tapering at the turn.
    split = len(outer)//2
    release = len(inner)//2
    fold = fam._bezier(outer[split], lerp2(start,cheek,.26),
                       lerp2(start,cheek,.70), inner[release], 28)
    crest = list(top[:-1])+list(crown[:-1])+list(outer[:split])
    front = crest+list(fold)+list(inner[release+1:])+lower[-2:0:-1]
    return tuple(tuple(full(x,y) for x,y in arc) for arc in (front,temple))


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
    """Reuse the cropped cloth families with the shoulders of the seated figure."""
    head_parts = head.build()
    collar_parts, opening = collar.build()
    left_root = collar_parts["A-collar-left"].plane_anchor("R")[0]
    right_root = collar_parts["A-collar-right"].plane_anchor("R")[0]
    bodice_parts = bodice.build(opening["Q_plane"], left_root, right_root)
    skin_parts, _ = skin.build(collar_parts, head_parts)
    sleeve_parts = seated_sleeves()
    hair_parts, hair_marks, hair_meta = hair.build()

    parts, marks = {}, []
    for group in (head_parts, collar_parts, bodice_parts, skin_parts, sleeve_parts,
                  hair_parts):
        for name_, part in group.items():
            parts[name_] = shift_sheet(part) if isinstance(part, SheetPart) else shift_planar(part)
    for name_, owner, cls, points, ink in hair_marks:
        marks.append((name_, owner, cls, shift_points(points), ink))
    return parts, marks, dict(opening=opening, hair=hair_meta)


# ---- the composition's landmarks ----------------------------------------------------
# One dict, so a tuning round is an edit here and nowhere else.  Every number is an
# image-pixel landmark read off the reference's crop while the layout was authored; the
# build itself never opens the image.

LAYOUT = dict(
    # The centre, radius, roll and tilt locate the entire hat.
    hat_center=(734., 251.), hat_radius=361., hat_roll=34., hat_tilt=73.,
    # the face, and the fringe that leaves only the lower half of it showing
    skull=(697.,275.), head_radius=79.,
    nod=9.,  # pitch about the local ear line
    head_turn=32.,  # the nose turns toward the far eye
    eye_roll=-2.,   # lift the near orbit with the tilt of the head
    bangs_anchors=((552.0, 212.0), (662.0, 116.0), (812.0, 220.0), (669., 263.)),
    bang_teeth=5, bang_depth=(226., 263.),
    # Each leaf is set by its stand, shoulder, outer turn and placket.
    collar_left=((698.,392.), (628.,406.), (566.,456.), (686.,440.)),
    collar_right=((752.,390.), (766.,404.), (822.,452.), (706.,438.)),
    back_reach=(865.,474.),
    # The loaded hip is the lateral turn of the cloth. The pelvis continues
    # behind it by the projected depth of the seat.
    seat_depth=42.,
    lap_supports=((197., 766.), (480., 776.), (795., 822.)),
    turn=31.,  # chest yaw toward the raised knees

)
# Let the shoulders lean back by one quarter of the neck width. The head keeps its
# gaze and the neck spans the new interval from jaw to collar stands.
def lean(layout, share):
    left,right = (layout["collar_"+side][0] for side in ("left","right"))
    dx = share*(right[0]-left[0])
    # Let the collar opening follow the head halfway as shoulders recede.
    # Outer shoulder and sleeve keep the full lean about the belt.
    return {**layout, "shoulder_shift":layout.get("shoulder_shift",0.)+dx,
            **{key:tuple((x+dx*(.5 if i in (0,3) else 1.),y)
                         for i,(x,y) in enumerate(layout[key]))
               for key in ("collar_left","collar_right")}}


def drape_collar(layout):
    # The collar stays at the throat but hangs lower on the chest.
    # Its shoulder fold takes half the drop of the points and knot.
    drop = math.dist(*(layout["collar_"+s][0] for s in ("left","right")))/2
    return {**layout, **{key:tuple((x,y+drop*t) for (x,y),t in
                             zip(layout[key],(0,.5,1,1)))
                        for key in ("collar_left","collar_right")}}


def turn_opening(layout):
    # The sailor points and bow ride the projecting front of the chest.
    # Their shared pin sits half a neck width ahead of the collar stands.
    left,right = (layout["collar_"+s][0] for s in ("left","right"))
    reach = math.dist(left,right)*.5*math.sin(math.radians(layout["turn"]))
    def leaf(points):
        x,y = points[-1]
        return (*points[:-1],(x-reach,y))
    return {**layout, **{key:leaf(layout[key]) for key in ("collar_left","collar_right")}}


LAYOUT = turn_opening(drape_collar(lean(LAYOUT,.25)))


def stream_lights():
    """Camera-plane lights cross in front of the lap, independent of the sitter."""
    # Keep the old light axis while changing only the last pair of facets.
    split = {}
    def band(name,intent,curve,width,folds,palette):
        banks = ([],[])
        a,b,c,d = ((x*WIDTH,y*HEIGHT) for x,y in curve)
        for i in range(2*folds+1):
            t = i/(2*folds)
            ab,bc,cd = (lerp2(p,q,t) for p,q in ((a,b),(b,c),(c,d)))
            p,q = lerp2(ab,bc,t),lerp2(bc,cd,t)
            x,y = lerp2(p,q,t)
            ux,uy = ((q[k]-p[k])/math.dist(p,q) for k in (0,1))
            # A broad facet catches light and then narrows into the
            # return. One bank folds more deeply on the inside of the bend.
            for side,bank in zip((-1,1),banks):
                phase = 1 if i%2==0 else -1
                spread = width*(.87+phase*(.29-.1*side))
                drift = -width*phase*(.21-.12*side)*math.sin(math.pi*t)
                bank.append((x+drift*ux-side*spread*uy,y+drift*uy+side*spread*ux))
        if name=="A-rose-stream":
            inside,outside = banks
            crest,foot = inside[-3:-1]
            prev,hip = outside[-6:-4]
            # Carry the outer bank down its own tangent to a narrow rose point.
            drop = 1.25*width
            tip = (hip[0]+drop*(hip[0]-prev[0])/(hip[1]-prev[1]),hip[1]+drop)
            # A single light forks. The cleft rises between the points,
            # and the inner fold opens again towards the amber shoulder.
            notch = (lerp2(tip,foot,.30)[0],hip[1]+.30*width)
            toe = (notch[0]+width,tip[1])
            bridge = notch[1]-.25*width
            peak = (lerp2(crest,foot,.25)[0],crest[1])
            # The top lobe bows towards the cool reflection. Its inner
            # return points back at the knee before the zigzag descends.
            crown = outside[0]
            shoulder = lerp2(crown,inside[0],.74)
            shoulder = (shoulder[0]+.38*width,shoulder[1]-.16*width)
            lower = (shoulder[0]-.52*width,inside[2][1])
            inlet = (inside[1][0]-.32*width,inside[1][1]+.24*width)
            # Open the turns progressively. A steep bank carries the
            # eye down the train, then a short shelf turns it right.
            step = (bridge-lower[1])/2.45
            def pleat(k):
                y = lower[1]+k*step-(2-k)*.28*step
                x = inlet[0]+(k-2)*.54*width
                reach = width*(.22+.58*k)
                return [(x,y),(x+reach,y-.32*step)]
            bend = lerp2(inlet,pleat(1)[0],.44)
            fold = [(bend[0]+.57*width,bend[1])]
            fold.extend(pleat(1))
            fold.extend(pleat(2))
            # Broad outside echoes at half the frequency of the
            # returning edge. Preserve both exits below the bridge.
            heel = (hip[0]-1.38*width,pleat(2)[1][1])
            elbow = (outside[3][0],pleat(1)[0][1])
            entry = (elbow[0]-.3*width,outside[2][1])
            hollow = (outside[1][0],entry[1]-.22*width)
            split[name] = ([crown,shoulder,lower,inlet]+fold+
                           [(fold[-1][0],bridge),peak,foot,toe,notch,tip,
                            hip,heel,elbow,entry,hollow])
        rim = banks[0]+banks[1][::-1]
        return dict(name=name,intent=intent,rim=round_bank(rim),axis=(a,d),stops=palette)

    def round_bank(rim):
        # Round each projected corner with a quadratic tangent to both edges.
        smooth = []
        for prev,point,nxt in zip(rim[-1:]+rim[:-1],rim,rim[1:]+rim[:1]):
            left,right = (lerp2(point,p,.14) for p in (prev,nxt))
            for k in range(6):
                u = k/5
                smooth.append(lerp2(lerp2(left,point,u),lerp2(point,right,u),u))
        return smooth

    rose = band("A-rose-stream","rose reflection curling left before turning amber",
                ((.37,.65),(.17,.79),(.31,.91),(.62,1.07)),.062*WIDTH,5,
                ((0,"#df446e"),(.46,"#df5550"),(.66,"#d65b51"),
                 (.87,"#e6af56"),(1,"#efad4c")))
    mint = band("A-mint-stream","the cooler return curling in from the other side",
                ((.86,.75),(.98,.84),(.96,.96),(.68,1.06)),.047*WIDTH,4,
                ((0,"#4586ac"),(.4,"#49cbbe"),(.76,"#51e098"),(1,"#92cd4b")))
    # A lime facet rises through the lower frame to the left of the
    # cyan return. Its two cheeks slope away from a rounded crest.
    from ..parts import families as fam
    width = WIDTH*.09
    peak = (.66*WIDTH,HEIGHT-.7*width)
    def cheek(side):
        x,y = peak
        reach = width*(1+.18*side)
        return fam._bezier(peak,(x+side*reach*.16,y),
                           (x+side*reach*.24,y+width*.51),
                           (x+side*reach,y+width*.9),32)
    lime = dict(name="A-lime-rise",intent="the green return of the lower light",
                rim=cheek(-1)[::-1]+cheek(1)[1:],
                axis=((peak[0]-width,HEIGHT),peak),
                stops=((0,"#c7af46"),(.68,"#58ca61"),(1,"#50d878")))
    # A rose glint wheels under the hand. Its taper follows the
    # angle of the turn, letting the broad mint light show through.
    radius = .061*WIDTH
    centre = (.868*WIDTH,.958*HEIGHT)
    def return_edge(side):
        points = []
        for i in range(65):
            t = i/64
            angle = math.pi*(1.59-1.28*t)
            spread = radius*(.025+.16*math.sin(math.pi*t)**2)
            r = radius+side*spread
            points.append((centre[0]+r*math.cos(angle),centre[1]+r*math.sin(angle)))
        return points
    halo = dict(name="A-rose-return",intent="pink rim turning amber where the currents cross",
                rim=return_edge(1)+return_edge(-1)[::-1],
                axis=((centre[0],centre[1]-radius),(centre[0],centre[1]+radius)),
                stops=((0,"#a83350"),(.48,"#aa3b57"),(1,"#d98356")))
    # Anchor colour travel to the outward fold rather than the chord
    # joining the two off-axis ends. Amber runs across the bottom bank.
    warm_head = rose["axis"][0]
    left = min(rose["rim"],key=lambda p:p[0])
    foot = max((p for p in rose["rim"] if p[1]<HEIGHT),key=lambda p:p[0])
    rose["axis"] = left,foot
    rose["rim"] = round_bank(split[rose["name"]])
    # The turquoise current cools the wrist and turns green below it,
    # even where its lower bend doubles back toward the left.
    start,end = mint["axis"]
    mint["axis"] = start,(start[0],end[1])
    # A cool facet opens beside the warm crest. Its inside point
    # crosses the rose bank, so the two lights screen together.
    start = warm_head
    span = .095*WIDTH
    top = (start[0]+span,start[1]-.34*span)
    bottom = (top[0]+.03*span,top[1]+1.54*span)
    def flank(side):
        corner = (top[0]+side*.80*span,top[1]+.76*span)
        return fam._bezier(top,(top[0]+side*.11*span,top[1]),
                           lerp2(top,corner,.74),corner,16)+fam._bezier(
                           corner,lerp2(corner,bottom,.27),
                           (bottom[0]+side*.12*span,bottom[1]),bottom,16)[1:]
    crest = dict(name="A-ice-crest",intent="cool crossing beside the rose crest",
                 rim=flank(-1)+flank(1)[-2:0:-1],axis=(top,bottom),
                 stops=((0,"#7388bd"),(.6,"#85a0cc"),(1,"#a597c9")))
    return rose,crest,mint,lime,halo


# Wind crosses the frame from the temple to the curled tips. The water
# shares the trough and crest, not the outline or visibility of the hair.
WIND_LOW = (455.,442.)
WIND_TIP = (107.,309.)


def washes():
    """Continuous fields in camera coordinates, shared across material seams."""
    far,_,_ = LAYOUT["lap_supports"]
    # Reflected warmth travels across the trailing lock toward the lower left.
    dx, dy = (lo-tip for lo,tip in zip(WIND_LOW,WIND_TIP))
    middle = (WIND_LOW[0]-dx/2, (WIND_LOW[1]+far[1])/2)
    scale = (far[1]-WIND_LOW[1])/(2*(dx*dx+dy*dy)**.5)
    cool = (middle[0]+dy*scale, middle[1]-dx*scale)
    warm = (middle[0]-dy*scale, middle[1]+dx*scale)
    return (
        ("sky", "cool overhead light warming near the horizon",
         ("A-local-composition-field",), (0,0), (0,far[1]),
         ((0,BACKGROUND_SKY),(1,"#f1e4e4"))),
        ("swell", "mint crest reflecting green below the curl",
         ("A-field-swell",), cool, warm,
         ((0,"#6fc9c2"),(1,"#abd6b1"))),
        ("strand", "rose reflected along both branches of the swept lock",
         ("A-hair-wisp","A-hair-loop","A-hair-streamer"),
         (0,WIND_TIP[1]), (WIND_LOW[0],WIND_TIP[1]),
         ((0,"#c9859e"),(.22,"#b38ba8"),(.6,HAIR_LIT),(1,HAIR_LIT))))


def field():
    """The crest turns below the lock, then falls away from the right shoulder."""
    from ..parts import families as fam
    far, knee, hip = LAYOUT["lap_supports"]
    low = WIND_LOW
    span = low[0]-WIND_TIP[0]
    crest = (WIND_TIP[0]+span*.12,WIND_TIP[1]+span*.12)
    rise = low[1]-crest[1]
    left = (-span*.16,crest[1]+rise)
    top = (low[0]+span*.82,low[1]-rise*1.32)
    toe = (WIDTH+span*.12,hip[1])
    bottom = HEIGHT+span*.22

    def arc(a,b,c,d):
        return fam._bezier(a,b,c,d,36)[:-1]
    def reach(p,dx,dy):
        return p[0]+dx*span,p[1]+dy*rise
    def layer(name,rim,color):
        return name,tuple(full(x,y) for x,y in rim),color

    # A horizontal tangent at both crest and trough, a rounded shoulder
    # above the right bank, and a steeper descent into the lower corner.
    swell = (arc(left,reach(left,.22,-.72),reach(crest,-.26,0),crest)
             +arc(crest,reach(crest,.32,0),reach(low,-.31,0),low)
             +arc(low,reach(low,.35,0),reach(top,-.35,0),top)
             +arc(top,reach(top,.41,0),reach(toe,-.52,-1.88),toe)
             +(toe,(toe[0],bottom),(left[0],bottom)))
    layers = [layer("A-field-swell",swell,"#79cbbf")]

    # A pale eddy enters from the left. Its concave bank turns the gaze
    # from the curl toward the lap instead of carrying a stripe across it.
    lip = (left[0],low[1]+rise*1.7)
    hook = (far[0]*1.16,low[1]+rise*.72)
    foot = (far[0]*.28,far[1]-.94*rise)
    drift = (knee[0],far[1]+rise*.63)
    pool = (arc(lip,reach(lip,.27,-.78),reach(hook,-.26,.07),hook)
            +arc(hook,reach(hook,-.25,.25),reach(foot,-.2,-.48),foot)
            +arc(foot,reach(foot,.27,.99),reach(drift,-.48,-.81),drift)
            +(drift,(left[0],bottom)))
    layers.append(layer("A-field-eddy",pool,"#e1e6dc"))
    # The shaded return rolls down from the lip toward the far knee.
    # Its whole lower body recedes behind the near blue current.
    root = reach(lip,0,-.72)
    bend = (foot[0],foot[1]-rise*.28)
    tail = (far[0],far[1])
    shade = (arc(root,reach(root,.16,.10),reach(bend,-.09,-.59),bend)
             +arc(bend,reach(bend,.12,.78),reach(tail,-.18,-.32),tail)
             +(tail,(tail[0],bottom),(root[0],bottom)))
    layers.append(layer("A-field-return",shade,"#80c5a0"))

    # The near current rises from below the knees, bends at the hip
    # and sinks toward the far edge. Its steep side leaves sky by the arm.
    start = (left[0],far[1]-.28*rise)
    # The near current rises over the far knee before sinking
    # behind the lap. Keep its turn by the hip fixed.
    throat = (knee[0],far[1]+.30*rise)
    peak = (hip[0],hip[1]-1.88*rise)
    end = (toe[0],hip[1]+1.68*rise)
    # Under the far knee the blue current curls back on itself.
    # Follow the knee spacing into a narrow lip at the incoming bank.
    toe_in = (far[0]*.08,start[1]+.12*rise)
    shelf = (far[0],far[1]+.12*rise)
    deep = (knee[0],bottom)
    bank = (arc(start,reach(start,.64,-.52),reach(throat,-.45,0),throat)
            +arc(throat,reach(throat,.28,0),reach(peak,-.86,0),peak)
            +arc(peak,reach(peak,.34,0),reach(end,-.92,-1.87),end)
            +(end,(end[0],bottom))
            +arc(deep,reach(deep,-.52,-.58),reach(shelf,.28,.12),shelf)
            +arc(shelf,reach(shelf,-.22,-.08),reach(toe_in,.12,.13),toe_in)
            +arc(toe_in,reach(toe_in,-.08,-.04),reach(start,.08,.01),start))
    layers.append(layer("A-field-bank",bank,"#4ca6ae"))
    return layers


# ---- the hat -----------------------------------------------------------------------

# ---- the head ----------------------------------------------------------------------

def collar_leaves(pin):
    L = LAYOUT
    # The collar terminates on the upper selvedge of the first return.
    # The two leaves share the throat seam and slope back onto the shoulders.
    from ..parts import families as fam
    collar_out = {}
    x, y, z = pin
    seam = (x, HEIGHT-y)
    throat = (x, sum(scale_about_xy((L[key][-1],))[0][1] for key in ("collar_left", "collar_right"))/2)
    for side, poly in (("left", scale_about_xy(L["collar_left"])),
                       ("right", scale_about_xy(L["collar_right"]))):
        name = f"A-collar-{side}"
        neck, shoulder = poly[:2]
        tip = lerp2(shoulder, poly[2], .29)
        # A curved V from the neck meets the top of the placket.
        inside = fam._bezier(throat, lerp2(throat,neck,.34),
                             (neck[0],lerp2(throat,neck,.67)[1]), neck)
        # At the widest part of the collar, the edge falls vertically.
        # Equal handles carry the shoulder roll into the lower binding.
        reach = min(math.dist(neck,tip),math.dist(tip,seam))/3
        above,below = ((tip[0],tip[1]+sign*reach) for sign in (-1,1))
        roll = fam._bezier(neck, lerp2(neck, shoulder, .56), above, tip)
        hem = fam._bezier(tip, below, lerp2(tip, seam, .72), seam)
        edge = tuple(full(*pt) for pt in inside + roll[1:] + hem[1:])
        slope = -.0012
        collar_out[name] = planar(
            name, f"the {side} leaf falling to the bow pin", z - slope*y,
            # Narrow contour around the neck, navy binding along the
            # underside from shoulder turn to pin. Share the turn once.
            edge, rows=[("free_edge", edge[:len(inside)+len(roll)-1], "neck and shoulder roll"),
                        ("hem", edge[-len(hem):], "sailor binding from the turn to the bow pin")],
            fill=COLLAR_BLUE, grad=(0., slope),
            authored=(("neck", neck), ("shoulder", shoulder), ("front", seam)))
    return collar_out


def skull_point(side,down,forward):
    """Orthographic pitch, yaw and roll of a landmark in head-radius units."""
    yaw,roll = (math.radians(LAYOUT[k]) for k in ("head_turn","eye_roll"))
    x,y = LAYOUT["skull"]
    r = LAYOUT["head_radius"]
    # Rotate the sagittal plane around the transverse ear axis before yaw.
    pitch = math.radians(LAYOUT["nod"])
    c,s = math.cos(pitch),math.sin(pitch)
    down,forward = c*down+s*forward,c*forward-s*down
    run = side*math.cos(yaw)-forward*math.sin(yaw)
    return (x+r*(run*math.cos(roll)-down*math.sin(roll)),
            y+r*(run*math.sin(roll)+down*math.cos(roll)))


ORBIT_ARC = math.radians(20)  # latitude about the ear line


def head_ring():
    # The cheeks are silhouette tangencies on a round cross-section.
    yaw = math.radians(LAYOUT["head_turn"])
    # The tangent slides over a rounded cheek as the head nods.
    # Invert the pitch at the support rather than rotating a fixed latitude.
    pitch = math.radians(LAYOUT["nod"])
    c,s = math.cos(pitch),math.sin(pitch)
    def tangent(sign):
        z = -sign*math.sin(yaw)
        # Move the widest part of the cheek with its orbital band.
        # Keep the projected cheek tangent below the outer canthus.
        level = .09 - .30*math.sin(ORBIT_ARC)
        return skull_point(sign*math.cos(yaw),level*c-z*s,z*c+level*s)
    # Carry the chin forward below the orbits. Keep the ear-to-chin
    # distance fixed as the lower jaw swings out from under the skull.
    reach = math.hypot(1.32,.21)
    jaw = math.radians(20)
    chin = skull_point(0,reach*math.cos(jaw),reach*math.sin(jaw))
    return chin,tangent(-1),skull_point(0,-1.57,.90),tangent(1)


def orbit(sign):
    # Seat the orbital band above the ear line along the
    # sagittal arc, keeping its reach from the ear axis.
    arc = ORBIT_ARC
    return skull_point(sign*.69,-.30*math.sin(arc),.30*math.cos(arc))


def head_parts(pin):
    L = LAYOUT
    chin, far_temple, skull_top, near_cheek = head_ring()
    # The near zygomatic arch projects beyond the round skull.
    # Keep the hair on its skull guide and carry the ear with the arch.
    skull_side = near_cheek
    reach = L["head_radius"]*.16
    angle = math.radians(L["eye_roll"])
    near_cheek = (skull_side[0]+reach*math.cos(angle),skull_side[1]+reach*math.sin(angle))
    # The far jaw stays almost straight under the foreshortened orbit.
    # The near cheek turns into a longer slope toward the chin.
    from ..parts import families as fam
    def jaw(cheek):
        far = cheek == far_temple
        height = chin[1]-cheek[1]
        dx = chin[0]-cheek[0]
        angle = (cheek[0]+dx*(.26 if far else .33),cheek[1]+height*(.66 if far else .74))
        # The arch dies into the original jaw angle above the throat.
        if not far:
            angle = (skull_side[0]+.33*(chin[0]-skull_side[0]),lerp2(skull_side,chin,.74)[1])
        lead = (cheek[0],cheek[1]+height*.37)
        tangent = lerp2(angle,chin,.21)
        before = (angle[0]-(tangent[0]-angle[0])*.5,angle[1]-(tangent[1]-angle[1])*.5)
        return fam._bezier(cheek,lead,before,angle,10)+fam._bezier(
            angle,tangent,lerp2(angle,chin,.87),chin,8)[1:]
    def forehead(cheek):
        # The brow rises nearly vertically above the far orbit.
        # On the near side it turns back toward the ear. Both curves
        # share the inclined tangent at the frontal eminence.
        far = cheek == far_temple
        temple = lerp2(cheek, (cheek[0], skull_top[1]), .81 if far else .48)
        dx = (cheek[0]-skull_top[0])*.58
        apex = (skull_top[0]+dx, skull_top[1]+dx*math.sin(math.radians(L["head_turn"])))
        return fam._bezier(cheek, temple, apex, skull_top, 18)
    vault = tuple(full(*pt) for pt in forehead(far_temple) + forehead(near_cheek)[-2::-1])
    jawline = jaw(near_cheek)[1:] + jaw(far_temple)[-2::-1]
    ring = vault + tuple(full(*pt) for pt in jawline)
    face = planar("A-face", "the narrow three-quarter face: compressed far side and full near cheek", 0.30,
                  ring, rows=[("silhouette", ring, "the face's outer boundary")],
                  fill=SKIN, authored=tuple((f"face_{i}", p) for i, p in enumerate((chin,far_temple,skull_top,near_cheek))))
    # Follow the near half of the actual jaw, from just beside the chin to
    # the angle under the ear. The jaw itself supplies the only ink here.
    arc = jaw(near_cheek)
    # The ear shares the cheek down to the first nape vertex.
    base = arc[:len(arc)*2//5+1]
    top,lobe = base[0],base[-1]
    r = L["head_radius"]
    rim = fam._bezier(top,(top[0]+.28*r,top[1]-.04*r),
                      (lobe[0]+.34*r,lobe[1]-.06*r),lobe,18)
    ear = planar("A-near-ear","near ear in the shadow of the temple curl",.30,
                 tuple(full(*q) for q in base+rim[-2:0:-1]), fill="#d9afc4",
                 rows=())
    # The jaw projects beyond the throat. Attach under the cheek, clear of the chin.
    joint = arc[len(arc)*2//5:len(arc)*3//4]
    collar_out = collar_leaves(pin)
    left, right = (scale_about_xy(L["collar_"+side]) for side in ("left","right"))
    throat = (pin[0], (left[-1][1]+right[-1][1])/2)
    # Sternomastoid contours descend to the collar stands. A triangular
    # bib of skin continues beneath the two leaves, ending at the pin.
    def side(start, leaf):
        stand, shoulder = leaf[:2]
        base = lerp2(stand, shoulder, .17)
        # Fan the tendon out before it reaches the collar rim.
        bend = (start[0],lerp2(start,stand,.58)[1])
        return fam._bezier(start,lerp2(start,bend,.64),lerp2(bend,base,.45),base)
    front, back = side(joint[-1],left),side(joint[0],right)
    seat = lerp2(throat,(pin[0],HEIGHT-pin[1]),.65)
    neck = planar("A-neck", "neck under the near jaw flaring into the sailor collar", .30,
                  tuple(full(*q) for q in joint + front[1:] + (seat,) + back[:0:-1]),
                  fill=SKIN_SHADE,
                  rows=[("silhouette",tuple(full(*q) for q in curve),purpose)
                        for curve,purpose in ((front,"throat under the chin"),
                                              (back,"nape behind the ear"))])
    anchors = L["bangs_anchors"]
    edge, fall = fringe(anchors, teeth=L["bang_teeth"], depth=L["bang_depth"])
    bang = planar("A-hair-bangs", "the fringe: hair falling over the forehead in points", LASH_Z+4*BROW_STEP,
                  edge, rows=[("hair_edge", edge, "the fringe's edge")],
                  fill=HAIR_SHADE,
                  authored=tuple((f"bang_{i}", a) for i, a in enumerate(anchors)))
    under = planar("A-hair-temple", "near temple fall under the swept brow lock",
                   .390, fall, rows=[("hair_edge", fall, "the hanging temple banks")],
                   fill=HAIR_LIT)
    return {"A-hair-temple": under, "A-face": face, "A-near-ear": ear, "A-neck": neck,
            "A-hair-bangs": bang, **collar_out}


def facial_axis():
    """Locate the projected bridge and nose tip relative to the jaw."""
    return (skull_point(0,0,.76),skull_point(0,.55,.88),head_ring()[0],
            LAYOUT["head_radius"],math.radians(LAYOUT["head_turn"]))


def nose_mark():
    # Trace the forward slope above the nose base. Keep the base
    # as a separate lower-face landmark for the lip seam.
    turn = tuple(skull_point(0,down,forward)
                 for down,forward in ((.35,.98),(.39,1.),(.41,1.03)))
    return ("A-nose","A-face","contact",
            flat_mark(catmull(turn,steps=8,closed=False),.345),NOSE_SHADE)


def eye_parts():
    """Project two orbital centres about the nose, lifting the near corner."""
    parts, lines = {}, []
    bridge,nose,chin,r,yaw = facial_axis()
    roll = math.radians(LAYOUT["eye_roll"])
    for side in ("left","right"):
        outward = -1 if side=="left" else 1
        span = math.sin(yaw)
        cx,cy = orbit(outward)
        rx = r*(.285+outward*.135*span)
        # Keep the side-to-side foreshortening, but let the globe extend
        # farther toward the brow and cheek on both sides.
        ry = r*(.37+outward*.04*span)

        def eye(u, v):
            # Tilt the outer canthus up. The lower lid is rounder than the upper.
            x = rx*u
            y = ry*(v*(.91+.09*v)-.16*u*outward)
            # Keep the brow on the skull. The eye turns inward below the
            # upper lash, with the stronger slope on the far cheek.
            x -= outward*max(0.,y+.55*ry)*(.18-.14*outward*span)
            return full(cx+x*math.cos(roll)-y*math.sin(roll),
                        cy+x*math.sin(roll)+y*math.cos(roll))

        def oval(x, y, w, h):
            return tuple(eye(x + w*math.cos(i*math.tau/72),
                             y + h*math.sin(i*math.tau/72)) for i in range(72))

        def layer(key, intent, depth, loop, fill):
            name = "A-"+key+"-"+side
            parts[name] = planar(name, side+" "+intent, depth, loop, fill=fill)

        # Averted gaze. The small reflected spot turns with the iris.
        gx, gy = -.196, .108
        focus, v = gx-.695*span, gy+.015
        # Share a gaze displacement in the rolled skull frame.
        # The narrower far eye constrains the placement of the pair.
        if outward < 0:
            px = eye(focus,v)
            dx,dy = px.u-cx,HEIGHT-px.v-cy
            lateral = dx*math.cos(roll)+dy*math.sin(roll)
            vertical = dy*math.cos(roll)-dx*math.sin(roll)
        else:
            # Invert the cheek lean and the curved vertical eye map.
            focus = (lateral+max(0.,vertical+.55*ry)*(.18-.14*span))/rx
            height = vertical/ry+.16*focus
            v = 2*height/(.91+math.sqrt(.91**2+.36*height))
            gx,gy = focus+.695*span,v+.04
        # Open the temple side around the globe. Keep the nasal corner,
        # pupil and brow fixed. Carry the lid seam and lash with the rim.
        def aperture(u,v):
            extension = .50*span*max(0.,u)**2 if outward>0 else 0.
            # Follow the temple out and down, carrying the eyelids and
            # lash together. The iris stays on the original globe.
            arc = min(1.,max(0.,u))**2 if outward>0 else 0.
            return eye(u+extension+.32*arc,v+.23*arc)
        # Span the globe between the nasal and temporal ends of the lash.
        # Run from screen right to left below, then back along the vault.
        nasal, temporal = (.08 if outward < 0 else .16), (.08 if outward < 0 else 0.)
        a,b = (temporal,nasal) if outward>0 else (nasal,temporal)
        def opening_point(i):
            angle = math.pi*i/36
            if i>36:
                t = (i-36)/36
                theta = math.pi*(1+b+t*(1-a-b))
                return aperture(math.cos(theta),math.sin(theta))
            u = math.cos(angle)
            start,end = math.pi*a, math.pi*b
            # Bring the lower lid to the corners while leaving the centre low.
            t = (1-u)/2
            x = (1-t)*math.cos(start)-t*math.cos(end)
            baseline = -(1-t)*math.sin(start)-t*math.sin(end)
            v = baseline+(1-baseline)*math.sin(angle)*math.sin(angle)
            # Carry the lower rim across the projected chord. The eye's
            # cheek shear would otherwise drag the arc toward the nose.
            right = aperture(math.cos(start),-math.sin(start))
            left = aperture(-math.cos(end),-math.sin(end))
            at = aperture(x,v)
            c,s = math.cos(roll),math.sin(roll)
            shift = ((1-t)*right.u+t*left.u-at.u)*c-((1-t)*right.v+t*left.v-at.v)*s
            return Point(at.u+shift*c,at.v-shift*s)
        layer("eye", "white between the lid returns", .36, tuple(opening_point(i) for i in range(72)), EYE_WHITE)
        # The near globe turns through the exposed outer corner.
        # Wrap both lids around its sides, sharing the scleral rim.
        # At the foreshortened far temple their thickness tapers away.
        opening = parts["A-eye-"+side].outline
        def rim(i):
            angle = i*math.tau/72
            u,v = math.cos(angle),math.sin(angle)
            if outward<0 and 0<i<36:
                # Wrap the cheek under the projected arc. Taper the
                # return into the far corners with the globe.
                edge = aperture(u,1.37*v)
                width = ry*(.18-.14*outward*span)*1.37*v
                return Point(edge.u-width*math.cos(roll),edge.v+width*math.sin(roll))
            return aperture(u*(1.16 if outward>0 else 1.), v*(1.37 if v>0 else 1.18))
        steps = range(36,-1,-1) if outward>0 else range(35,0,-1)
        layer("lower-lid", "cheek rising over the base of the globe", .377,
              tuple(opening[:37])+tuple(rim(i) for i in steps), SKIN)
        # The upper socket runs behind the lash fold and ends where
        # the cheek begins. Use the same two endpoint samples.
        layer("socket", "skin returning around the upper globe", .377,
              tuple(opening[36:])+tuple(opening[:1])+
              tuple(rim((-i)%72) for i in reversed(steps)), SKIN)

        # The far eye supplies a common projected excursion for the
        # iris, its coloured return and the pupil as the gaze drops.
        if outward < 0:
            lowered = eye(focus,v+.30)
            look = lowered.u-px.u,lowered.v-px.v
        def gaze(ring):
            return tuple(Point(p.u+look[0],p.v+look[1]) for p in ring)

        # Under the raised lid the upper iris leans toward the pupil.
        # Keep the equator and lower half, carrying the crown inward.
        def pigment(i):
            angle = i*math.tau/72
            u,v = math.cos(angle),math.sin(angle)
            lift = min(v,0.)**2 if outward>0 else 0.
            # Extend the upper pigment under the descending lid.
            # Recover the lost height at the crown, tapering to the equator.
            return eye(gx+.695*u+(focus-gx)*lift*.65,
                       gy+.805*v-.10*lift+.32*min(v,0.))
        layer("iris", "deep upper iris in the lash shadow", .365,
              gaze(pigment(i) for i in range(72)), IRIS_BLUE)
        layer("iris-deep", "rose light returning through the lower iris", .37,
              gaze(oval(gx,gy+.29,.575,.45)), IRIS)
        layer("pupil", "pupil turned toward the far cheek", .372,
              gaze(oval(focus,v,.14,.23)), PUPIL_GREEN)
        layer("glint", "reflected light on the cornea", .375,
              # Keep a narrow interval above the pupil on the blue bank.
              gaze(oval(focus,v-.38,.105,.135)), HIGHLIGHT)

        # The dark limbal ring belongs to the blue pigment. Its ends
        # disappear under the lids and behind the returning rose light.
        owner = "A-iris-"+side
        border = parts[owner].outline
        lines.append(("A-limbus-"+side, owner, "free_edge",
                      flat_mark(border+border[:1], .365), EYE_DARK))

        # Arc parameter runs from inside to outside on both eyes. Upper ink
        # broadens over the iris and turns down with the outer corner.
        lid, ridge, crease, fold = [], [], [], []
        for i in range(25):
            t = i/24
            a = math.pi*(.08+.84*t)
            # Turn the opening along the globe. Lift the nasal corner
            # and let the temple end reach the lateral equator.
            if outward > 0:
                a += .08*math.pi
            u, v = -outward*math.cos(a), -math.sin(a)
            # Lower the raised middle while retaining the turned corners.
            # The odd term shifts the near lid crest toward the nose.
            arc = math.sin(math.pi*t)
            drop = .52*arc**2
            if outward > 0:
                drop = .52*arc**2 + .36*u*arc
            # Let both lashes settle over the iris, retaining the canthi.
            rest = .14*arc**2
            drop += rest
            lid.append(aperture(u, v+drop))
            fold.append(aperture(u, v-.12))
            width = .08 + .29*math.sin(math.pi*.79*t)
            ridge.append(aperture(u*(1+width*.42), v+drop-width))
            crease.append(aperture(u*.86, v-.49+.5*rest))
        # Turn the last tuft under the thick outer edge.
        tip = aperture(1.19*outward, .14 if outward > 0 else -.12)
        layer("upper-lid", "skin unfurling behind the upper lashes", .378,
              tuple(lid + fold[::-1]), SKIN)
        layer("lash", "weighted upper lid and outer lash", .38,
              tuple(lid + [tip] + ridge[::-1]), EYE_DARK)
        # Deepen the roots along the middle of the lash fan.
        lines.append(("A-lash-root-"+side, "A-lash-"+side, "lash",
                      flat_mark(lid[4:-4], .38), EYE_DARK))
        lines.append(("A-lid-"+side, "A-eye-"+side, "fold_edge",
                      flat_mark(crease[3:-3], .38), EYE_DARK))
        brow = tuple(eye(outward*u, -1.51+.17*u*u+.045*u) for u in (-.86,-.5,0,.5,.86))
        # Climb toward the forehead apex, narrowing with the skull vault.
        apex = head_ring()[2]
        brow = tuple(full(*lerp2((p.u,HEIGHT-p.v),apex,.20)) for p in brow)
        layer("brow", "softly lifted eyebrow", .335, brow, HAIR_INK)

    parts["_lash_marks"] = lines
    # Place the resting seam just above the halfway point of
    # the projected lower face. Both landmarks follow the head.
    mouth = lerp2(nose,chin,.47)
    # The lips meet in a short tapered dash. Carry the slight
    # downward slant with the skull and foreshorten it in yaw.
    parts["A-mouth"] = planar("A-mouth", "fine seam of the closed lips",
                              .35, ellipse(*mouth, .06*r*math.cos(yaw), .009*r, 10+math.degrees(roll)), fill="#674247")
    return parts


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


def hair_parts(opening,cuff):
    L = LAYOUT
    out, marks = {}, []
    # Behind the visible locks, hair emerges at the inside of the sweatband.
    # The loose edge falls farther on the near side and blows away from the neck.
    roots = opening[len(opening)//2 + 1: -6]
    chin,left,_,_ = head_ring()
    reach = L["back_reach"]
    rows = []
    for i in range(13):
        t = i/12
        row = []
        for j, (x, y, z) in enumerate(roots):
            v = j/(len(roots)-1)
            u, w = lerp2(left, reach, v)
            # The nape descends behind the jaw. Only the temple fan
            # carries the wind away from the far side of the face.
            tuck = max(0.,1-j/(2*len(roots)//3))
            end_x = u - (chin[0]-left[0])*(1-v)*(1-.8*tuck)
            end_y = chin[1] + (reach[1]-chin[1])*v**3
            # Short nape hair between the two longer side falls.
            radius = L["head_radius"]
            end_y -= .78*radius*math.exp(-((end_x-chin[0])/radius)**2)
            sweep = -math.sin(math.pi*t)*(chin[0]-left[0])*(.72-v)*(1-tuck)
            row.append((x + t*(end_x-x) + sweep, y + t*(HEIGHT-end_y-y),
                        z + (.12-z)*t))
        rows.append(tuple(row))
    out["A-hair-back"] = SheetPart(
        name="A-hair-back", intent="hair emerging beneath the inner hat band behind the cheeks",
        front_fill=HAIR_LIT, back_fill=HAIR_SHADE, grid=tuple(rows))
    # Split each swept section at its turning line. Both tones own the same seam.
    def lock(label, intent, route, radius, depth, shaded=False, count=24, root=None):
        name = "A-hair-" + label
        a, b, c, d = route
        sections = []
        for i in range(count+1):
            if i == 0 and root is not None:
                sections.append(root)
                continue
            t = i/count
            ab, bc, cd = (lerp2(p, q, t) for p,q in ((a,b),(b,c),(c,d)))
            p, q = lerp2(ab, bc, t), lerp2(bc, cd, t)
            x, y = lerp2(p, q, t)
            dx, dy = q[0]-p[0], q[1]-p[1]
            width = radius*(.02 + (1-t)**.85*(.55 + 1.25*math.sin(math.pi*t)))
            # Let the rear hair leave the fork before gravity turns
            # the flying end down. Differentiate the displaced centreline.
            if label == "fall-right" and t>.25:
                run = (t-.25)/.75
                fall = 1.5*radius*run**2
                tilt = 2*1.5*radius*run/(.75*3)
                x,y = x-fall,y+fall
                dx,dy = dx-tilt,dy+tilt
            # Ease the rear sheet behind the sleeve lining after the branch.
            if label == "fall-right" and t>.25:
                depth = .255-.085*min(1.,(t-.25)*3)**2
            if root is not None:
                # The lock widens only after clearing the sweatband.
                # At emergence, the two shared edges determine its width.
                release = min(1.,t*4)
                half = math.dist(root[0],root[-1])/2
                width = half+(width-half)*release*release*(3-2*release)
            if label == "underlock":
                # The narrow waist is a projection of the turning hair.
                width = radius*(.04 + .96*abs(math.cos(math.pi*t))**2)
                width *= min(1.,(1-t)*7+.02)
            if label == "fall-left":
                # Retain width at the handoff to the wind.
                width += .38*radius*t**3
            unit = width / math.hypot(dx, dy)
            # The outer bank opens over the shoulder before the sheet
            # twists edge-on at the cuff. Root and lower arc stay paired.
            banks = (-1,.38,1) if shaded else (-1,1)
            if label == "underlock" and t < .5:
                banks = (-1-4*math.sin(2*math.pi*t)**2,1)
            sections.append(tuple((x-dy*unit*k, HEIGHT-y-dx*unit*k, depth(t) if callable(depth) else depth)
                                  for k in banks))
        for j, tone in enumerate((HAIR_LIT, HAIR_SHADE) if shaded else (HAIR_LIT,)):
            owner = name + ("-shade" if j else "")
            out[owner] = SheetPart(name=owner, intent=intent + (" in shadow" if j else ""),
                                   front_fill=tone, back_fill=tone,
                                   grid=tuple(row[j:j+2] for row in sections))
        if label == "fall-right":
            # A fine outer strand parts from the lit bank, turns
            # edge-on, then continues out on the wind.
            first,last = count//3,3*count//4
            rim,body = [],[]
            for i,(a,b,_) in enumerate(sections):
                t = (i-first)/(last-first)
                opening = math.sin(math.pi*t)**2 if 0<t<1 else 0.
                def across(k):
                    return tuple(p+k*(q-p) for p,q in zip(a,b))
                rim.append((a,across(.22-.16*opening)))
                body.append((across(.22+.47*opening),b))
            # The outer strand leaves the bottom of the window on the
            # wind. Inherit the actual seam and turn its section normal
            # from the root tangent toward the free end of the strand.
            launch = last
            a,b = rim[launch]
            cx,cy = (a[0]+b[0])/2,(a[1]+b[1])/2
            half = math.dist(a,b)/2
            angle = math.atan2(a[0]-b[0],a[1]-b[1])
            # The sheet runs right and down in the picture. Integrate a
            # turn from its tangent to a nearly horizontal tip.
            turn = angle*.86
            reach = 2.6*radius
            rim = rim[:launch+1]
            # A gust turns the tip earlier. Integrate the tangent at
            # each interval midpoint, keeping arc length per step.
            x,y = cx,cy
            steps = 3*(count-launch)
            for i in range(1,steps+1):
                t = i/steps
                mid = angle-turn*(1-(1-t+.5/steps)**3)
                x += reach*math.cos(mid)/steps
                y -= reach*math.sin(mid)/steps
                theta = angle-turn*(1-(1-t)**3)
                wide = half*(1-t**3*.97)*(1+.65*math.sin(math.pi*t))
                rim.append(tuple((x+k*wide*math.sin(theta),y+k*wide*math.cos(theta),a[2])
                                 for k in (1,-1)))
            out[name] = dataclasses.replace(out[name],grid=tuple(body))
            strand = name+"-rim"
            out[strand] = SheetPart(name=strand, intent="a fine strand enclosing a window of sky",
                                    front_fill=HAIR_LIT, back_fill=HAIR_LIT, grid=tuple(rim))
            # The split alone exposes two new hair boundaries.
            for owner,bank,col in ((strand,rim,1),(name,body,0)):
                marks.append((owner+"-parting",owner,"hair_edge",
                              tuple(row[col] for row in bank[first:]),HAIR_INK))
        # Ink follows the two free boundaries, leaving the turn unlined.
        for col, side in ((0,"outer"),(-1,"inner")):
            owner = name + ("-shade" if shaded and col else "")
            if label == "fall-right" and col == 0:
                owner = strand
            marks.append((name+"-"+side, owner, "hair_edge",
                          tuple(row[col] for row in (rim if label == "fall-right" and col == 0 else sections)), HAIR_INK))
        return sections

    far, _, near, _ = L["bangs_anchors"]
    temple = lerp2(far, near, .12)
    ear = lerp2(near, far, .12)
    # The main strand descends alongside the cheek before turning
    # to feed the wind. A finer hook peels off above it.
    radius = L["head_radius"]
    # Short forelocks descend from the fringe in the orbital frame.
    # The broad end crosses the nasal bank of the upper lash.
    cx,cy = orbit(1)
    roll = math.radians(L["eye_roll"])
    def above_eye(run,drop):
        return (cx+radius*(run*math.cos(roll)-drop*math.sin(roll)),
                cy+radius*(run*math.sin(roll)+drop*math.cos(roll)))
    # The fine tip lies between the lower fan and the swept lock.
    lock("brow-fan", "lower fringe crossing the inner lash",
         tuple(above_eye(*q) for q in ((-.76,-1.27),(-.72,-.79),
              (-.54,-.40),(-.14,-.22))), .151*radius, LASH_Z+BROW_STEP, count=36)
    # A fine separate tip bends toward the outer bank of the iris.
    lock("brow-fine", "fine neighbour sweeping past the outer lash",
         tuple(above_eye(*q) for q in ((-.41,-1.12),(-.38,-.73),
              (-.08,-.41),(.22,-.12))), .054*radius, LASH_Z+2*BROW_STEP, count=36)
    # Sweep a separate layer from the turning vault across the finer
    # forelock. Its root tucks under the crown, its tip follows the orbit.
    root = skull_point(.54,-1.67,.80)
    lock("brow-sweep", "swept forelock crossing its fine neighbour",
         (root, skull_point(.64,-1.18,.80), above_eye(-.23,-.68),
          above_eye(.28,-.39)), .18*radius, LASH_Z+3*BROW_STEP, count=36)
    def from_temple(dx,dy):
        return temple[0]+dx*radius,temple[1]+dy*radius
    # Keep this continuous temple fan in front of the whole eye, including the lid.
    fan = lock("fall-left", "far temple fanning out under the brim",
               (temple,from_temple(.36,.64),from_temple(.45,1.26),
                from_temple(.02,1.89)), .20*radius, LASH_Z+BROW_STEP, True)
    # Pick up the near sweep on the rear hair below the sweatband.
    # Fork along two successive mesh edges of the rear fall. The lit
    # and shaded portions share the middle root and then lift free.
    branch = tuple(row[2*len(roots)//3] for row in rows[2:5])
    rx, ry, _ = branch[1]
    near_fan = lock("fall-right", "the near mass blowing out behind the arm",
         ((rx, HEIGHT-ry), (889,329), (885,608), (1090,674)), 45, .255, True, root=branch)
    # A forelock peels off the near fan along its shaded seam. The
    # strand turns edge-on at the cuff, then opens into the wind.
    start = near_fan[len(near_fan)//4][1:]
    a,b = start
    base = ((a[0]+b[0])/2, HEIGHT-(a[1]+b[1])/2)
    width = math.dist(a,b)/2
    def sweep(u,v):
        return base[0]+u*radius,base[1]+v*radius
    def lift(t):
        s = min(1.,t*6)
        return a[2]+(.405-a[2])*s*s*(3-2*s)
    # Wind turns the narrow section over the outside of the binding.
    # Keep the root tangent and free end. Solve the second handle
    # from the cubic midpoint weights 1:3:3:1 at the cuff.
    _,_,outer,inner = map(cuff.frame.support().local_to_world,cuff.outline)
    gx,gy,_ = tuple(p+(q-p)/16 for p,q in zip(outer,inner))
    first,tip = sweep(1.05,2.25),sweep(3.18,5.93)
    handle = tuple((8*m-p-3*q-r)/3 for m,p,q,r in
                   zip((gx,HEIGHT-gy),base,first,tip))
    lock("underlock", "the outer cuff guides the windblown strand",
         (base,first,handle,tip),
         width,lift,count=48,root=start)
    # One entire section of the temple fan feeds a windblown lock. Split
    # it at the turn, each daughter inheriting one interval of the parent.
    def extend(start, handles, end_width, count, swell=0.):
        a, b = start[0],start[-1]
        origin = ((a[0]+b[0])/2, HEIGHT-(a[1]+b[1])/2)
        radius = math.dist(a,b)/2
        # The first tangent is perpendicular to the incoming cross-section.
        lead, control, end = handles
        first = (origin[0]+lead*(a[1]-b[1])/(2*radius),
                 origin[1]+lead*(a[0]-b[0])/(2*radius))
        result = [start]
        for i in range(1,count+1):
            t = i/count
            ab,bc,cd = (lerp2(p,q,t) for p,q in ((origin,first),(first,control),(control,end)))
            p,q = lerp2(ab,bc,t),lerp2(bc,cd,t)
            x,y = lerp2(p,q,t)
            dx,dy = q[0]-p[0],q[1]-p[1]
            ease = t*t*(3-2*t)
            half = radius+(end_width-radius)*ease+swell*math.sin(math.pi*t)**2
            unit = half/math.hypot(dx,dy)
            result.append(tuple((x-dy*unit*k, HEIGHT-y-dx*unit*k, a[2])
                                for k in ((-1,0,1) if len(start)==3 else (-1,1))))
        return result

    def plume(label,intent,grid):
        name = "A-hair-"+label
        out[name] = SheetPart(name=name,intent=intent,grid=tuple(grid),
                              front_fill=HAIR_LIT,back_fill=HAIR_LIT)
        for col,edge in ((0,"outer"),(-1,"inner")):
            marks.append((name+"-"+edge,name,"hair_edge",tuple(r[col] for r in grid),HAIR_INK))

    valley = extend(fan[-1], (84,(512,WIND_LOW[1]),WIND_LOW), 4, 28)
    wave = valley + extend(valley[-1],(114,(200,WIND_TIP[1]),WIND_TIP),16,48,-3)[1:]
    plume("streamer","the full temple lock borne left along the breeze",wave)
    high = extend(wave[-1][1:], (148,(74,112),(147,207)),.24,44)
    # The upper curl turns edge-on as it rises out of the bend.
    # Keep the shaft, the centreline and the last cross section.
    turn = min(range(len(high)), key=lambda i: sum(p[0] for p in high[i]))
    for i in range(turn+1,len(high)-1):
        a,b = high[i]
        t = (i-turn)/(len(high)-1-turn)
        span = math.dist(a,b)
        tip = math.dist(*high[-1])
        pinch = .5*(1-tip/span)*math.sin(t*math.pi/2)**2
        high[i] = tuple(tuple(p+pinch*(q-p) for p,q in zip(left,right))
                        for left,right in ((a,b),(b,a)))
    plume("wisp","the fine upper tip turning back toward the sky",high)
    low = extend(wave[-1][:2], (144,(-37,529),(67,553)),6,48,2)
    low += extend(low[-1], (53,(185,512),(126,473)),.38,32,2)[1:]
    plume("loop","lower end curling under its own weight",low)
    lock("curl-left", "the shorter tip turning back towards the jaw",
         (temple,from_temple(-.44,.76),from_temple(-.55,1.37),
          from_temple(-.16,1.38)), .085*radius, CURL_Z)
    # Locks fall from the temples and turn in under the jaw. The near
    # lock comes forward at cheek height, then curls back to the neck.
    lock("lock-left", "a fine wisp brushing the far cheek",
         tuple(skull_point(*p) for p in ((-1.31,-.78,.31),(-.94,-.06,.31),
               (-1.38,.76,.42),(-.69,1.22,.49))), 14, .409)
    # At the cheek the lock releases from the temple, rolls outward
    # under the ear, then turns in again beside the neck.
    root = skull_point(1.34,-.78,.15)
    chin,_,_,cheek = head_ring()
    end = (chin[0]+.62*radius,chin[1]+.17*radius)
    spine = []
    for i in range(73):
        t = i/72
        release = max(0.,(t-.41)/.59)
        # Keep the temple tangent. Below the cheek let the first broad
        # half turn carry the hair inward, then unwind beside the neck.
        x = lerp2(root,cheek,.8*math.sin(math.pi*t))[0]
        x += .10*radius*math.sin(math.pi*t)
        advance = math.sin(math.pi*release/2)
        swing = radius*(.21-.09*release)
        centre = end[0]+(cheek[0]-end[0])*(1-advance)
        weight = min(1.,release*3)
        x = x+(centre+swing*math.cos(3.5*math.pi*release)-x)*weight**2*(3-2*weight)
        y = root[1]+(end[1]-root[1])*t
        spine.append((x,y))
    # Fan the horizontal root into sections normal to the falling strand.
    # Limit their spread by the local radius so the inner bank can turn.
    normals, widths = [], []
    for i,b in enumerate(spine):
        t = i/(len(spine)-1)
        a,c = spine[max(0,i-1)],spine[min(len(spine)-1,i+1)]
        chord = math.dist(a,c)
        cross = abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))
        half = radius*(.016+.14*(1-t))
        if cross:
            turn = math.dist(a,b)*math.dist(b,c)*chord/(2*cross)
            half = min(half,.62*turn)
        blend = min(1.,t/.41)
        angle = math.atan2(c[0]-a[0],c[1]-a[1])*blend
        normals.append((math.cos(angle),math.sin(angle)))
        widths.append(half)
    # Each inner bank must turn before adjacent normals meet. Spread
    # that narrowing up and down the strand, at most one in four.
    def det(a,b):
        return a[0]*b[1]-a[1]*b[0]
    for i,(n,m) in enumerate(zip(normals,normals[1:])):
        gap = (spine[i+1][0]-spine[i][0],spine[i][1]-spine[i+1][1])
        if abs(det(n,m))>1e-9:
            for j,other in ((i,m),(i+1,n)):
                limit = abs(det(gap,other)/det(n,m))
                widths[j] = min(widths[j],.8*limit)
    for direction in (1,-1):
        order = list(range(len(spine)))[::direction]
        for i,j in zip(order,order[1:]):
            widths[j] = min(widths[j],widths[i]+math.dist(spine[i],spine[j])/4)
    curl = []
    for b,n,half in zip(spine,normals,widths):
        dx,dy = half*n[0],half*n[1]
        curl.append(tuple((b[0]+k*dx,HEIGHT-b[1]+k*dy,.409) for k in (1,-1)))
    plume("lock-right","the temple curl turning past the cheek to the neck",curl)
    # Ink only the two outside contours of the sweep.
    for col, label in ((0, "far"), (-1, "near")):
        marks.append((f"A-hair-back-{label}", "A-hair-back", "hair_edge",
                      tuple(row[col] for row in rows), HAIR_INK))
    return out, marks


# ---- the seated lower mass ---------------------------------------------------------

def chest():
    """Turn the shoulders about the collar stands, lifting the nearer arm."""
    left,right = (LAYOUT["collar_"+side][0] for side in ("left","right"))
    neck = lerp2(left,right,.5)
    # The rib cage stays over the belt at full lean even when the
    # collar opening reaches forward to meet the neck.
    neck = (neck[0]+LAYOUT["shoulder_shift"]*.5,neck[1])
    yaw = math.radians(LAYOUT["turn"])
    radius = math.dist(left,right)*2.05
    centre = (neck[0]+radius*.22*math.sin(yaw),neck[1]+radius*.6)
    return centre,radius,yaw


def seated_sleeves():
    """Cut both sleeves between the turned chest and the hanging upper arms."""
    centre,r,yaw = chest()
    from ..parts.frames import HEIGHT as crop_height
    result = {}
    for side,sign,pattern in (("left",-1,sleeve.LEFT),("right",1,sleeve.RIGHT)):
        x = centre[0]+sign*r*math.cos(yaw)
        y = centre[1]-sign*r*.22*math.sin(yaw)
        # The far upper arm foreshortens as it passes behind the rib cage.
        length = r*(1.32+sign*.26*math.sin(yaw))
        # The near upper arm points toward the viewer as the shoulder
        # turns. Project its reach before swinging the sleeve forward.
        if sign > 0:
            length *= math.cos(yaw)
        # Let the arm swing with the added lean about the fixed belt.
        # Preserve shoulder-to-cuff length as the elbow comes toward the lap.
        shift = LAYOUT["shoulder_shift"]
        # The reach belongs to the torso, independent of skirt and hip edits.
        angle = math.atan2(shift,2.25*r)
        c,s = math.cos(angle),math.sin(angle)
        cuff = (x+length*(sign*.29*c-s),y+length*(c+sign*.29*s))
        origin = full(x,y)
        seat = Point(origin.u-CROP_SHIFT[0],origin.v-CROP_SHIFT[1])
        spec = dict(pattern,cuff_xy=(cuff[0]-CROP_SHIFT[0],
                                   cuff[1]-HEIGHT+CROP_SHIFT[1]+crop_height),
                    z=.305+sign*.036*math.sin(yaw))
        if sign>0:
            # Broad sailor binding below the puff, loose around the elbow.
            spec.update(cuff_radius=.30*r,band_depth=.41*r,underarm_ease=.40*r)
        result.update(sleeve._sleeve("A-"+side,spec,seat))
    return result


def pelvis_back():
    x,y = LAYOUT["lap_supports"][-1]
    return x+LAYOUT["seat_depth"],y


def belt(v,drop):
    """The belt wraps across the forward side of the loaded hip."""
    _,knee,hip = LAYOUT["lap_supports"]
    shoulder,r,yaw = chest()
    pivot = lerp2(pelvis_back(),knee,.44)
    half = .78*r*math.cos(yaw)
    x = pivot[0]+(2*v-1)*half
    y = pivot[1]-r*(1.19-.35*drop)
    y += (hip[1]-knee[1])*.2*(v-.5)+r*.09*math.sin(math.pi*v)
    # The belt dips over the lap. Gather the blouse toward the near hip,
    # leaving its lower rim freer to bow around the seated pelvis.
    fullness = math.sin(math.pi*v)
    y += r*(.07+.035*drop)*fullness*(.65+.7*v)
    return x,y


def waist_parts():
    # The belt turns toward the near hip. Only its upper and lower rims carry ink.
    rims = [tuple(full(*belt(i/24,t)) for i in range(25)) for t in (0,1)]
    anchor = rims[0][12]
    slope = .00009*math.sin(chest()[2])
    band = planar("A-waist-band","belt wrapping around the seated pelvis",
                  .32-slope*anchor.u,rims[0]+rims[1][::-1],fill=CREAM_SHADE,
                  grad=(slope,0.),rows=[("contact",rim,why) for rim,why in zip(
                      rims,("blouse gathers into the belt","skirt leaves the belt"))])
    # The far end of the waist tie opens behind the descending bow.
    # Keep its gathered root on the projected centre of the belt.
    _,r,yaw = chest()
    root = belt(.5,.5)
    def wing(u,v):
        spread = 1-v
        reach = r*(1.45-.3*math.sin(yaw))
        x = root[0]-spread*reach*(1-.12*(2*u-1)**4)
        height = r*(.26+1.08*spread**.8)
        y = root[1]+height*(u-.5)+r*.12*spread**2
        z = .16-.023*spread**2+.007*math.sin(math.pi*u)*spread
        return x,HEIGHT-y,z
    tie = cloth_sheet("A-waist-wing","far wing gathered behind the belt",
                      wing,"#4da6b3",16,20)
    # One turn from the upper seam around the free end to the lower seam.
    edge = (tie.grid[0][::-1]+tuple(row[0] for row in tie.grid[1:])+tie.grid[-1][1:])
    return {band.name:band,tie.name:tie},[("A-wing-edge",tie.name,"free_edge",edge,CONTOUR_INK)]


def blouse(parts):
    """Drape a single blouse between both sleeve seats and the gathered waist."""
    sleeves = [parts["A-"+s+"-sleeve"] for s in ("left","right")]
    seats = [p.frame.support().local_to_world(p.anchors["seat"].point) for p in sleeves]
    left,right = belt(0,.42),belt(1,.42)
    stands = [scale_about_xy(LAYOUT["collar_"+s])[0] for s in ("left","right")]
    a,b = seats
    # The yoke rises to the collar between the two puffed sleeve caps.
    def section(u,v):
        shoulder = lerp2(a,b,v)
        span = math.sin(math.pi*v)
        lift = (HEIGHT-sum(q[1] for q in stands)/2-shoulder[1])*span
        # Gather the blouse slightly inside the belt ends.
        x,y = belt(.02+.96*v,.42)
        fullness = math.sin(math.pi*u)
        px = shoulder[0]*(1-u)+u*x + (2*v-1)*fullness*(right[0]-left[0])*.036
        py = (shoulder[1]+lift)*(1-u)+(HEIGHT-y)*u
        # The yoke turns away from each sleeve cap. The lower blouse
        # comes forward to tuck under the belt.
        # The upper seam rolls away from the planes of both sleeve caps.
        turn = v*v*(3-2*v)
        depth = a[2]*(1-turn)+b[2]*turn - .032*span
        # The rib cage carries the cloth forward below the hollow collar.
        # Project its rounded front toward the far side as the torso turns.
        yaw = chest()[2]
        # Leave the sleeve caps room by rounding off the outer chest earlier.
        arch = fullness**2*span**4
        px -= (right[0]-left[0])*.22*math.sin(yaw)*arch
        return px,py,depth*(1-u)+(.301+.008*v)*u+.033*math.cos(yaw)*arch
    cloth = cloth_sheet("A-bodice-upper","blouse from both sleeve seats to the waist",
                      section,CREAM,16,24)
    lines = [("A-blouse-yoke",cloth.name,"contact",cloth.grid[0],FOLD_INK)]
    for side,col in (("left",0),("right",-1)):
        lines.append(("A-blouse-side-"+side,cloth.name,"silhouette",
                      tuple(row[col] for row in cloth.grid),CONTOUR_INK))
    # The opening follows the forward meridian of the turned rib cage.
    # Sample on the actual two triangles of each cloth cell, including depth.
    def on_shirt(u,v):
        a,b = u*(len(cloth.grid)-1),v*(len(cloth.grid[0])-1)
        i,j = min(int(a),len(cloth.grid)-2),min(int(b),len(cloth.grid[0])-2)
        p,q = cloth.grid[i][j:j+2]
        r,s = cloth.grid[i+1][j:j+2]
        h,w = a-i,b-j
        return tuple((1-max(h,w))*x+max(w-h,0)*y+max(h-w,0)*z+min(h,w)*t
                     for x,y,z,t in zip(p,q,r,s))

    def front(u):
        return .5-math.sin(chest()[2])*(.29+.13*u)
    lines.append(("A-blouse-placket",cloth.name,"hem",
                  tuple(on_shirt(i/96,front(i/96)) for i in range(97)),CUFF_NAVY))
    # Short compression folds at the two sides of the opening. They splay
    # away from the gathered foot, with more room on the near side.
    for sign,side in ((-1,"far"),(1,"near")):
        def pleat(t):
            u = 1-(.31+.045*sign)*t
            v = front(u)+sign*(.095+.075*t+.032*math.sin(math.pi*2*t))
            return on_shirt(u,v)
        lines.append(("A-blouse-tuck-"+side,cloth.name,"contact",
                      tuple(pleat(i/40) for i in range(41)),FOLD_INK))
        for i in range(2):
            def pinch(t):
                u = .9-.12*i+(.035+.019*sign)*t*t
                v = front(u)+sign*t*(.108+.026*i)
                return on_shirt(u,v)
            lines.append((f"A-blouse-pinch-{side}-{i}",cloth.name,"fold_edge",
                          tuple(pinch(k/16) for k in range(17)),FOLD_INK))
    # The loose fronts begin on the same seam as the fitted lining.
    # Keep a channel for the facing as it turns with the chest.
    centre = 24*front(.875)
    # Snap numerical residue only. A duplicate knot gives a zero-area face.
    if abs(centre-round(centre)) < 1e-10:
        centre = round(centre)
    for side,start,end,sag in (("far",centre-4,centre-1,.16),
                               ("near",centre+2,centre+7,.38)):
        # Include every crossed grid knot so the whole seam stays on cloth.
        cols = [start,*range(math.floor(start)+1,math.ceil(end)),end]
        def hanging(t,w):
            col = cols[round(w*(len(cols)-1))]
            w = (col-start)/(end-start)
            if t == 0:
                return on_shirt(.75,col/24)
            x,y,z = on_shirt(.875,col/24)
            wave = math.sin(math.pi*w)
            if t <= .5:
                a = on_shirt(.75,col/24)
                return tuple(p+(q-p)*2*t for p,q in zip(a,(x,y,.34+.006*wave)))
            # More fabric hangs beside the near hip. Turn up at the corners.
            bx,by = belt(.02+.96*col/24,.1+sag*wave)
            return tuple(p+(q-p)*(2*t-1) for p,q in
                         zip((x,y,.34+.006*wave),(bx,HEIGHT-by,.336+.008*wave)))
        # At the opening, excess fabric banks above a slanting valley.
        # From the placket the valley descends and dies into the side.
        # The seam and the turn halfway down retain their material knots.
        def gathered(t,w):
            col = cols[round(w*(len(cols)-1))]
            u = (col-start)/(end-start)
            away = u if side=="near" else 1-u
            slope = .28+.18*away
            if t<.5:
                s = t*4*slope if t<=.25 else slope+(t-.25)*4*(.5-slope)
            else:
                s = t
            x,y,z = hanging(s,w)
            # Two unequal banks flank the crease. The upper one spills
            # into the opening. The lower one rolls over the belt.
            bank = math.sin(4*math.pi*t)**2
            load = (1-away)**2
            hem = max(0.,2*t-1)
            if t<.5:
                width = math.dist(on_shirt(.75,start/24),on_shirt(.75,end/24))
                toward = -1 if side=="near" else 1
                x += toward*width*load*(.14*bank-.06*math.sin(2*math.pi*t)**4)
                z += .012*bank*(1-away)
            # Part of the drop is taken up in the two rolls.
            _,low = belt(.02+.96*col/24,.1+sag*math.sin(math.pi*u))
            _,high = belt(.02+.96*col/24,.1)
            return x,y+hem*(low-high)*.5,z

        flap = cloth_sheet("A-blouse-fall-"+side,"gathered front hanging over belt",
                           gathered,CREAM,16,len(cols)-1)
        parts[flap.name] = flap
        # A thin contact separates cream cloth from its lining and the belt.
        rim = tuple(row[0] for row in flap.grid)+flap.grid[-1][1:]+tuple(
            row[-1] for row in flap.grid[-2::-1])
        lines.append((flap.name+"-rim",flap.name,"contact",rim,FOLD_INK))
    return cloth,lines


def lap_point(u, v):
    """One continuous bolt: waist (u=0), bent knees (1), hanging train (2)."""
    far, near, hip = LAYOUT["lap_supports"]
    # A level sweep across the knees bows slightly between the two supports.
    spread = hip[0] - far[0]
    x = hip[0] - (1-v) * spread
    between = (x - far[0]) / (near[0] - far[0])
    seat = min(1., max(0., between))
    y = lerp2(far, near, seat)[1] + 17 * math.sin(math.pi * seat)
    turn = max(0., (x-near[0]) / (hip[0]-near[0]))
    y += (hip[1]-near[1]) * turn**2
    ridge = (x, y)
    gather = belt(v,.58)
    # Depth rises toward the viewer over the nearer thigh and falls under the turn.
    z = .237 + .018 * math.sin(math.pi*v)
    if u <= 1:
        px, py = lerp2(gather, ridge, u)
        depth = .271 + u * (z - .271)
    else:
        drop = u - 1
        # Gravity takes the cloth down the shin before the wind fans the hem.
        # Preserve the displacement at the foot and the near-side binding.
        flare = drop*drop*(3-2*drop)
        phase = drop + (flare-drop)*(1-v)**3
        px = x + drop * spread * (.18*v - .08) - far[0] * 1.55 * (1-v)**3 * math.sin(phase * math.pi * .7)
        # The train fans outward from the loaded side, its bias dying
        # away across the width of the bolt toward the far shin.
        px += drop * v**4 * LAYOUT["seat_depth"] * 3
        py = y + drop * (HEIGHT + 90 - y)
        # The far side rounds the projecting kneecap before falling.
        # A quarter turn releases the cloth sideways with a horizontal
        # tangent, then hands it back to gravity at full vertical speed.
        radius = (near[0]-far[0])/3
        reach = (near[0]-far[0])/spread
        side = max(0.,1-v/reach)**2
        length = drop*(HEIGHT+90-y)
        angle = min(math.pi/2,length/radius)
        # The knee supports the cloth until it leaves the bend. Blend
        # into the wind displacement instead of adding both excursions.
        release = min(1.,length/(near[0]-far[0]))
        support = side*(1-release**2*(3-2*release))
        px += support*(x-1.5*radius*math.sin(angle)-px)
        py -= support*radius*(angle-1+math.cos(angle))
        depth = z - .029 * drop
    return px, HEIGHT-py, depth


def settle(point):
    x,y,z = suspended(compress(point))
    # The upper thigh rounds out beneath the belt. Both leaves
    # follow its flank, returning to the loaded hip under the wrist.
    _,_,hip = LAYOUT["lap_supports"]
    waist = belt(1,1)
    t = (HEIGHT-y-waist[1])/(hip[1]-waist[1])
    if 0<t<1:
        axis = belt(.5,1)[0]
        side = min(1.,max(0.,(x-axis)/(hip[0]-axis)))
        # Follow the receding side of the thigh as it turns away from the knee.
        roundness = side**2*(27/4)*t*t*(1-t)
        x += LAYOUT["seat_depth"]*roundness
        z -= .018*roundness
    return x,y,z


def compress(point):
    """Compress the rise above the knee line, preserving the hanging cloth."""
    x,y,z = point
    far,near,_ = LAYOUT["lap_supports"]
    waist = belt(0,.58)
    # At the near knee the fabric is nearly level. The gathered side
    # climbs back to the belt, outside the span between the knees.
    t = min(1.,max(0.,(waist[0]-x)/(waist[0]-near[0])))
    line = far[1]+(near[1]-far[1])*(x-far[0])/(near[0]-far[0])
    rise = max(0.,line-(HEIGHT-y))
    # Let the bolt settle over the near knee. Leave a quarter of
    # the lift for the thickness of the gathered cloth.
    # Let the far hip fall before the cloth spreads across the knee.
    t = 1-(1-t)**2
    return x,y-.75*t*t*(3-2*t)*rise,z


def suspended(point):
    """Carry slack between the knees into the upper edge of the train."""
    x,y,z = point
    far,near,_ = LAYOUT["lap_supports"]
    span = near[0]-far[0]
    u = (x-far[0])/span
    # A shallow hollow takes up slack between the raised roll and
    # the pull from the belt. Fade the load before the hanging seam.
    pin = belt(0,.58)[0]
    distance = (x-near[0])/(pin-near[0])
    if abs(distance)<1:
        offset = HEIGHT-y-near[1]
        weight = (1-distance**2)**2*math.exp(-(max(0.,offset)/(.17*span))**2)
        y -= .062*span*weight
    if not 0 < u < 1:
        return x,y,z
    # Tension at either knee levels the tangent. Below the crest the
    # hanging panel gradually resumes its own gravitational fall.
    gap = math.sin(math.pi*u)**2
    fall = max(0.,HEIGHT-y-lerp2(far,near,u)[1])
    weight = math.exp(-(fall/(span*.42))**2)
    return x,y-span*.06*gap*weight,z


def lap_sheet(name, intent, sample, fill, rows=10, cols=24, drape=settle):
    return cloth_sheet(name, intent, lambda u,v: drape(sample(u,v)), fill, rows, cols)


def cloth_sheet(name, intent, sample, fill, rows=10, cols=24):
    grid = tuple(tuple(sample(i/rows, j/cols) for j in range(cols+1))
                 for i in range(rows+1))
    return SheetPart(name=name, intent=intent, grid=grid, front_fill=fill, back_fill=fill)


def on_lap(u, v, lift):
    x, y, z = lap_point(u, v)
    return x, y, z + lift


APRON_KNEE, APRON_LOOP = .18, .64


def apron_span(s):
    return .32 + .64*s


def apron_drop(s):
    # The near knee lifts the binding. A deeper loop hangs beside the hip.
    knee = math.exp(-((s - APRON_KNEE)/.13)**2)
    loop = math.exp(-((s - APRON_LOOP)/.24)**2)
    # The trailing end rises onto the hip rather than hanging free.
    hitch = math.exp(-((1-s)/.22)**2)
    return 1.11 + .33*loop - .14*knee - .39*hitch


def fluted_point(u,s,lift):
    """Pull the two shoulders of the hanging loop toward one another."""
    far,knee,hip = LAYOUT["lap_supports"]
    x,y,z = on_lap(u,apron_span(s),lift)
    width = hip[0]-knee[0]
    # The side that passes over the knee curls early. The opposite
    # side returns at hip height, then opens into the hanging loop.
    def pleat(centre,level):
        return math.exp(-((x-centre)/(.31*width))**2
                        -((HEIGHT-y-level)/(.14*width))**2)
    knee_turn = pleat(knee[0],knee[1]+.105*width)
    side_turn = pleat(hip[0]-.12*width,hip[1])
    # Fan out the side of the apron from the belt over the loaded
    # thigh. Keep the near knee pinned and carry the whole return.
    q = min(1.,max(0.,(s-APRON_KNEE)/(APRON_LOOP-APRON_KNEE)))
    carry = q*q*(3-2*q)*min(1.,u/apron_drop(s))/6
    return x+width*(.15*knee_turn-.25*side_turn+carry),y,z


def rising_edge(x,y,s):
    # Lift the binding up the flank. Below the hip the hanging loop
    # keeps its full length. Weight the rise toward the side of the lap.
    _,_,hip = LAYOUT["lap_supports"]
    top = belt(1,1)[1]
    t = (HEIGHT-y-top)/(hip[1]-top)
    if not 0<t<1:
        return 0.
    # The side seam stays on the thigh. Gather the last third
    # of the rising branch between the low loop and this fixed edge.
    q = min(1.,max(0.,(s-APRON_LOOP)/(1-APRON_LOOP)))
    side = q**6*(1-q)**2/(.75**6*.25**2)
    return (hip[1]-top)*.30*side*(27/4)*t*t*(1-t)


def spread_over_knees(point,s):
    """The loose apron fans toward the far knee while the waist stays pinned."""
    x,y,z = point
    far,near,_ = LAYOUT["lap_supports"]
    pin = belt(0,.58)[0]
    # Seat the lifted material station on the moving knee. Fan the
    # outer corner independently and leave the belt undisturbed.
    corner = apron_point(1,0)[0]
    lift = apron_point(1,APRON_KNEE)[0]
    def ease(a,b):
        t = min(1.,max(0.,(x-a)/(b-a)))
        return t*t*(3-2*t)
    fan = -(near[0]-far[0])/3
    hold = near[0]-lift
    drift = (fan+(hold-fan)*ease(corner,lift)
             if x<lift else hold*(1-ease(lift,pin)))
    # Seat each station over its final support after spreading.
    # Both the binding and apron use the same landed position.
    x,y,z = settle((x+drift,y,z))
    return x,y+rising_edge(x,y,s),z


def apron_point(t,s):
    u = t*apron_drop(s)
    # Spread the upper apron over the far facing. Ease the pull
    # to zero at both sewn edges and across the first gathered pleat.
    x,y,z = fluted_point(u,s,.022)
    far,near,_ = LAYOUT["lap_supports"]
    sweep = (near[0]-far[0])*.18*(1-s)**3*(4*t*(1-t))**2
    return x-sweep,y,z


def binding_support(t,s):
    # The facing is sewn to the binding and recedes below it.
    # On the lifted side the facing spreads out toward the hip,
    # across the pull of the curved binding rather than along it.
    x,y,z = apron_point(1,s)
    _,knee,hip = LAYOUT["lap_supports"]
    span = hip[0]-knee[0]
    outward = math.tanh(10*(s-APRON_LOOP))*math.tanh(10*(s-APRON_KNEE))
    width = span*(.038+.095*math.cos(math.pi*s)**4)
    # Take up the extra drop at the hip seam, retaining the
    # narrow facing width from the middle of the apron.
    side = max(0.,(s-APRON_LOOP)/(1-APRON_LOOP))
    drop = width+(.038*span-width)*side**2
    # Past the low point gravity draws the facing down alongside
    # the hip. Let the bias run out at the side seam.
    bias = min(1., (1-s)/(1-APRON_LOOP))
    # Let the lining hang straighter as the thigh turns to the side.
    bias = bias**2
    edge = (x+2*width*t*outward*bias, y-drop*t, z-.006*t)
    # A broad lining opens where the outer panel rides up over the
    # knee. The fold narrows again as the long hanging loop takes over.
    ease = .10*math.exp(-((s-APRON_KNEE)/.16)**2)
    # Fold a third of the loose facing back into the knee seam.
    # The return on the hanging side still opens to its full width.
    u = apron_drop(s)+t*(.024+.13*math.cos(math.pi*s)**4+ease)*2/3
    loose = fluted_point(u,s,.022-.006*t)
    mix = min(1.,max(0.,(s-APRON_KNEE)/(APRON_LOOP-APRON_KNEE)))
    return tuple(a+(b-a)*mix for a,b in zip(loose,edge))


# A woven navy stripe travels with the cloth. Neither leaf adds depth.
BORDER_BLUE = "#334767"


class BoundReturn(SheetPart):
    """Carry a stripe on the seated leaf between the seam allowance and the turn."""
    def faces(self):
        stride = 2*(len(self.grid[0])-1)
        # The first two intervals are the exposed allowance. Divide the
        # six paired intervals evenly between border and plain return.
        start,stop = 2*stride,5*stride
        # Carry the border around the bent knee and down the turned edge.
        # A bridge one stripe wide joins the two banks before the hollow.
        cols = stride//2
        knee = round(APRON_KNEE*cols)
        low = round(APRON_LOOP*cols)
        bridge = knee+(low-knee)//3
        def woven(k):
            i,j = divmod(k//2,cols)
            if bridge<=j<bridge+3:
                return 2<=i<10
            return start<=k<stop or (bridge<=j<low and 7<=i<10)
        # From the low loop to the hip, pair material rows and share
        # its diagonal too. Reverse the winding on the returning leaf.
        faces = super().faces()
        from ..parts.frames import two_sided_fill
        turn = (len(self.grid)+1)//2
        for i in range(turn,len(self.grid)-1):
            for j in range(low,cols):
                a,b = self.grid[i][j:j+2]
                c,d = self.grid[i+1][j:j+2]
                k = i*stride+2*j
                for idx,tri in enumerate(((a,c,b),(c,d,b))):
                    fill = two_sided_fill(*tri,self.front_fill,self.back_fill)
                    faces[k+idx] = (tri,fill,self.name)
        return [(tri,BORDER_BLUE if woven(k) else fill,name)
                for k,(tri,fill,name) in enumerate(faces)]


class BoundTrain(SheetPart):
    """A scalloped border sewn from the knee thread to the hip selvedge."""
    def dye(self, i, j):
        # Hang one shallow arch between the tuck root and the side seam.
        t = (j-KNEE_THREAD)/(TRAIN_COLS-KNEE_THREAD)
        sag = (FALL/2)*4*t*(1-t)
        return i-KNEE_ROOT-sag

    def faces(self):
        # Cut only in material space. Every new point stays on its parent plane.
        def divide(poly,level):
            low,high = [],[]
            for (a,u),(b,v) in zip(poly,poly[1:]+poly[:1]):
                if u<=level: low.append((a,u))
                if u>=level: high.append((a,u))
                if min(u,v)<level<max(u,v):
                    left,right = (a,b) if u<v else (b,a)
                    t = (level-min(u,v))/abs(v-u)
                    knot = tuple(x+(y-x)*t for x,y in zip(left,right))
                    low.append((knot,level))
                    high.append((knot,level))
            return low,high

        out = []
        for k,(tri,fill,name) in enumerate(super().faces()):
            i,j = divmod(k//2,TRAIN_COLS)
            if j<KNEE_THREAD:
                out.append((tri,fill,name))
                continue
            corners = [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            del corners[1 if k%2 else 3]
            poly = [(p,self.dye(*ij)) for p,ij in zip(tri,corners)]
            top,rest = divide(poly,-.75)
            stripe,bottom = divide(rest,.75)
            for ring,colour in ((top,fill),(stripe,BORDER_BLUE),(bottom,fill)):
                for a in range(1,len(ring)-1):
                    out.append(((ring[0][0],ring[a][0],ring[a+1][0]),colour,name))
        return out


def turned_band(direction=1):
    """One folded facing. Winding exposes the reverse on the rising lip."""
    steps = 8
    def point(i,j):
        s = j/64
        reach = .27+.61*math.cos(math.pi*s)**2
        # Pair the knots of the return with the hanging fabric. Two
        # intervals between the seam and the lip are left uncovered.
        if i<2:
            return binding_support((1-reach)*i/2,s)
        t = abs(i-steps)/(steps-2)
        x,y,z = binding_support(1-reach*t,s)
        return x,y,z+(direction*.012*t if i>steps else 0.)
    # The free folded edge hangs from the high side past the hollow.
    # It cannot follow the seam back into the nip. Ease the extra width
    # out to the fold on both leaves, keeping the seam and trim pinned.
    low = round(64*APRON_LOOP)
    allowance = [0.] * 65
    reach = point(steps,low)[0]
    for j in range(low,65):
        edge = point(steps,j)[0]
        reach = max(reach,edge)
        allowance[j] = reach-edge
    def drape(i,j):
        x,y,z = point(i,j)
        gain = max(0.,1-abs(i-steps)/(steps-2))
        x,y,z = spread_over_knees((x+gain*allowance[j],y,z),j/64)
        # The free lip rolls forward over the cap of the raised knee.
        # Its crown leans toward the far knee. Keep the sewn turn fixed.
        far,near,_ = LAYOUT["lap_supports"]
        span = near[0]-far[0]
        along = (j/64-APRON_KNEE*.75)/APRON_KNEE
        rise = max(0.,(i-steps)/(steps-2))
        curl = rise*rise*math.exp(-along*along*2)
        # Unroll the lining below the lifted knee. Feed the extra
        # cloth out towards the shin, leaving both ends and seam fixed.
        run = (j/64-APRON_KNEE)/(APRON_LOOP-APRON_KNEE)
        fullness = math.sin(math.pi*run)**2 if 0 < run < 1 else 0.
        # Gather the slack beneath the knee. The hanging side closes
        # before the longer sweep of the apron reaches its lowest point.
        slack = span*.28*fullness**3*min(1.,i/steps)
        # Wind the free leaf back to the end of the sewn stripe.
        # Its material station returns from row eight to row five.
        exposed = 3/steps
        slack *= 1-exposed*rise
        # The hanging turn carries extra length vertically. Its weight
        # falls toward the apron loop after clearing the raised knee.
        weight = fullness**2*run*2
        y -= span*.12*weight*max(0.,1-abs(i-steps)/3) if i<=steps else span*.12*weight*(1-rise)
        x -= slack
        y -= slack*.47
        return x-.075*span*curl,y+.16*span*curl,z+.05*rise*math.exp(-along*along)
    rows = tuple(tuple(drape(i,j) for j in range(65)) for i in range(2*steps-1))
    return BoundReturn(name="A-underskirt",intent="facing lifting back over its hanging side",
                     grid=rows,front_fill=MINT,back_fill=PALE_BLUE)


FAR_DROP = .5


def far_row():
    # Keep one material station at the return, independent of pose.
    return TRAIN_BEND + round(.4*TRAIN_BEND)


def seat_turn(u):
    # Redistribute the hanging rows on either side of the turn.
    # Do not move either the knee ridge or the end of the bolt.
    if u<=1:
        return u
    far,near,_ = LAYOUT["lap_supports"]
    drop = FAR_DROP*(near[0]-far[0])/(HEIGHT+90-far[1])
    knot = far_row()/TRAIN_BEND-1
    if u-1<=knot:
        return 1+(u-1)*drop/knot
    return 2-(2-u)*(1-drop)/(1-knot)


def far_turn(u):
    """The far facing curls around the projecting knee and flares below it."""
    far,near,_ = LAYOUT["lap_supports"]
    span = near[0]-far[0]
    drop = (u-1)*(HEIGHT+90-far[1])/span
    # Narrow at the ridge where the inner skirt pushes past the outer cloth.
    bend = min(1.,abs(drop-FAR_DROP)/FAR_DROP)
    # Measure the throat across the bolt. The upper arch opens over
    # the dark knee and the lower return flares toward the shin.
    # The facing draws in over the kneecap. Recover its full breadth
    # toward the waist over the same material run as the hanging turn.
    crown, throat = .14, .05
    if drop<0:
        release = min(1.,-drop/FAR_DROP)
        return crown + (.33-crown)*release**2*(3-2*release)
    if drop<FAR_DROP:
        return throat + (crown-throat)*bend**2.5
    return throat + (.286-throat)*math.sqrt(bend)


def far_facing(u,s):
    return on_lap(u, s*far_turn(u), .015)


# The dark train releases from the raised knee and the gathered hip.
# A pressed valley and its return are indexed across the hanging bolt.
TRAIN_COLS = 32
TRAIN_VALLEYS = tuple(round(TRAIN_COLS*apron_span(s)) for s in (APRON_KNEE,APRON_LOOP))


TRAIN_BEND = 22
KNEE_ROOT = TRAIN_BEND + 3
KNEE_THREAD = TRAIN_COLS//2
FALL = TRAIN_BEND*3//4


def knee_grain(row):
    # The lifted thread slips diagonally toward the far shin.
    t = min(1.,max(0.,(row-KNEE_ROOT)/(FALL+TRAIN_BEND-KNEE_ROOT)))
    return KNEE_THREAD + t*(TRAIN_VALLEYS[0]-KNEE_THREAD)


def train_point(t,s):
    u = 2*t
    # The train shares the turn at the far edge. Fade the resampling
    # across the shin before reaching the loaded thigh.
    u += (seat_turn(u)-u)*max(0.,1-s/apron_span(0))**2
    drop = max(0.,u-1)
    x,y,z = lap_point(u,s)
    if not drop:
        return x,y,z
    # Bias the hanging threads toward the far shin. The selvedges and
    # knee line stay on the original support while the centre swings free.
    v = s - .19*math.sin(math.pi*s)*drop
    x,y,z = lap_point(u,v)
    j = s*TRAIN_COLS
    # Pin the gathered crease directly under the moving near knee.
    # Ease the displacement through the neighbours and lose it at the foot.
    root_drop = (KNEE_ROOT-TRAIN_BEND)/TRAIN_BEND
    pin = lap_point(1+root_drop, KNEE_THREAD/TRAIN_COLS-.19*root_drop)[0]
    pull = LAYOUT["lap_supports"][1][0]-pin
    influence = min(drop/root_drop,(1-drop)/(1-root_drop))
    x += pull*influence*max(0.,1-abs(j-KNEE_THREAD)/5)
    def recess(centre,hand=1):
        distance = hand*(j-centre)
        return max(0.,1-abs(distance)/(5 if distance<0 else 2))
    depth = z-.052*drop*(recess(knee_grain(u*TRAIN_BEND))+recess(TRAIN_VALLEYS[1],-1))
    # The near knee throws a knife pleat into the hanging train.
    # Gather two adjacent threads below the pinned root. The far bank
    # rolls forward and the near one recedes behind it before release.
    distance = u*TRAIN_BEND-KNEE_ROOT
    width = j-KNEE_THREAD
    if 0 < distance < FALL and -2 <= width <= 1:
        load = math.sin(math.pi*distance/FALL)
        pitch = (LAYOUT["lap_supports"][-1][0]-LAYOUT["lap_supports"][0][0])/TRAIN_COLS
        if width in (-1,0):
            x -= (2*width+1)*1.45*pitch*load
        # Transfer the old slanting valley to the two returning banks.
        # Keep the relief until the cloth has fully opened again.
        blend = min(1.,2*load)
        depth = (1-blend)*depth + blend*(z+(.004 if width < 0 else -.023))
    return x,y,depth


# Each tuck takes two material columns of the apron. Its root is gathered
# into the belt and its valley dies out before the hanging panel turns.
TUCKS = (("A-fold-mint", "long gather over the thigh", 36, 36),
         ("A-fold-shadow", "short gather beside the hip", 52, 24))


class Apron(SheetPart):
    """The two turned strips own their cells, sharing the same boundary vertices."""
    def faces(self):
        cols = len(self.grid[0])-1
        result = []
        for index, face in enumerate(super().faces()):
            i,j = divmod(index//2,cols)
            if i >= TUCKS[-1][3] and j >= TUCKS[-1][2]-2:
                continue
            if not any(i < stop and col-1 <= j <= col for _,_,col,stop in TUCKS):
                result.append(face)
        # Cut the raised panel between the last pleat root and the side.
        # Follow every attachment in order, including the concave binding.
        from scripts.articulated_construction import triangulate_polygon
        left = TUCKS[-1][2]-2
        panel = self.grid[TUCKS[-1][3]:]
        rim = (tuple(row[left] for row in panel) + panel[-1][left+1:]
               + tuple(row[-1] for row in panel[-2::-1]) + panel[0][-2:left:-1])
        points = {(x,y): (x,y,z) for x,y,z in rim}
        for tri in triangulate_polygon(tuple(Point(x,y) for x,y,z in rim)):
            result.append((tuple(points[p.u,p.v] for p in tri),self.front_fill,self.name))
        return result


def gathered_apron():
    # Fan each half-row between fixed outer edges and the pleat banks.
    # The closing nip reopens gradually in the uncreased hanging cloth.
    rows,cols = 56,64
    grid = []
    for i in range(rows+1):
        knots = [(0,0.)]
        for _,_,col,stop in TUCKS:
            t = min(1.,i/stop)
            release = max(0.,(i-stop)/(rows-stop))
            half = 3*(1-t)+.15*t+(.85*release)
            knots.extend(((col-1,col-half),(col,col),(col+1,col+half)))
        knots.append((cols,float(cols)))
        # Keep the existing pull lines and the outer roll fixed.
        knots.extend((j,float(j)) for j in (30,42,48,58))
        knots.sort()
        row = []
        for j in range(cols+1):
            (a,u),(b,v) = next((l,r) for l,r in zip(knots,knots[1:]) if l[0]<=j<=r[0])
            s = (u+(v-u)*(j-a)/(b-a))/cols
            x,y,z = spread_over_knees(apron_point(i/rows,s),s if i==rows else 0.)
            for _,_,col,stop in TUCKS:
                if j==col and i<stop:
                    z -= .005*(1-i/stop)
            row.append((x,y,z))
        grid.append(tuple(row))
    grid = tuple(grid)
    panel = Apron(name="A-skirt-front",intent="light apron rolling over the near knee",
                  grid=grid,front_fill=MINT,back_fill=MINT)
    parts = {panel.name:panel}
    for name,intent,col,stop in TUCKS:
        strip = tuple(row[col-1:col+2] for row in grid[:stop+1])
        parts[name] = SheetPart(name=name,intent=intent,grid=strip,
                                front_fill=PALE_BLUE,back_fill=PALE_BLUE)
    return parts


def lower_parts():
    # Both faces of the folded hem rest on the same underlying train.
    def facing(t,s):
        return far_facing(seat_turn(t*2),s)

    # Share the outer rim stations with the train where it turns back.
    rows = 2*TRAIN_BEND
    # The reverse starts on the actual turn of the facing.
    turn_row = far_row()
    # Gather the outer return toward its own selvedge. The bolt
    # opens sooner under load and leaves a standing pale rib.
    def pleat_width(t):
        return .04+.48*math.sin(math.pi*t)**1.45

    def reverse(t,s):
        # The outer corner turns back under the facing at the end of the drop.
        u = seat_turn(2*(turn_row+round(t*(rows-turn_row)))/rows)
        width = far_turn(u)*pleat_width(t)
        return on_lap(u,s*width,.021)

    # The second pleat starts farther down the same bolt. Carry the
    # grain around the tuck and fan out as the hanging cloth opens.
    run = rows-turn_row
    nip = round(run/3)
    def inner(t,s):
        step = nip+round(t*(run-nip))
        u = seat_turn(2*(turn_row+step)/rows)
        opening = math.sin(math.pi*t)**.7
        outer = pleat_width(step/run)
        rib = (1-opening)*.32+.025
        inner_edge = outer+rib
        width = (.94-inner_edge)*(.04+.96*opening)
        return on_lap(u,far_turn(u)*(inner_edge+s*width),.021)

    return {
        "A-skirt-teal": lap_sheet("A-skirt-teal", "deep skirt carried over both knees",
                                 train_point, "#29546a", rows, TRAIN_COLS),
        **gathered_apron(),
        "A-fold-cream": lap_sheet("A-fold-cream", "return of pale fabric over the far knee",
                                  facing, MINT, rows, 12),
        "A-underskirt": turned_band(),
        "A-inner-return": lap_sheet("A-inner-return","blue underside of the second hem pleat",
                                    inner,PALE_BLUE,run-nip,8),
        "A-far-reverse": lap_sheet("A-far-reverse","cool underside of the outer hem",
                                      reverse,PALE_BLUE,rows-turn_row,8),
    }


def lap_marks(parts):
    apron = parts["A-skirt-front"].grid
    far = parts["A-fold-cream"].grid
    # Fold tension runs from the lifted edge toward the near knee.
    roll = parts["A-far-reverse"].grid
    inner = parts["A-inner-return"].grid
    train = parts["A-skirt-teal"].grid
    def thread(start, end):
        # Follow a pull in material coordinates, splitting at every edge
        # of the actual triangle pair, including the diagonal u-v = integer.
        a,b = start
        c,d = end
        cuts = {0.,1.}
        for x,y in ((a,c),(b,d),(a-b,c-d)):
            for k in range(math.floor(min(x,y))+1,math.ceil(max(x,y))):
                cuts.add((k-x)/(y-x))
        for t in sorted(cuts):
            u,v = a+t*(c-a),b+t*(d-b)
            i,j = min(int(u),len(train)-2),min(int(v),len(train[0])-2)
            h,w = u-i,v-j
            p,q = train[i][j:j+2]
            r,s = train[i+1][j:j+2]
            yield tuple((1-max(h,w))*x+max(w-h,0)*y+max(h-w,0)*z+min(h,w)*l
                        for x,y,z,l in zip(p,q,r,s))

    # The pale facing and the train share rows but drift laterally.
    # Locate the thread just beneath the tip, on the covered side.
    turn = far_row()
    under = max(j for j,p in enumerate(train[turn]) if p[0]<=far[turn][-1][0])
    bend = len(train)//2
    # The seat controls the hanging length independently of the far turn.
    release = round(bend*4/11)
    knee,hip = TRAIN_VALLEYS
    # Valleys lose skylight. The narrow return catches the cool reflection
    # used inside the facing, while transverse tension leaves a softer dent.
    def tint(light, fraction):
        dye = bytes.fromhex(parts["A-skirt-teal"].front_fill[1:])
        reflected = bytes.fromhex(light[1:])
        return "#" + bytes(round(a+(b-a)*fraction) for a,b in zip(dye,reflected)).hex()
    valley_ink = tint("#000000", .52)
    return_ink = tint(PALE_BLUE, .24)
    tension_ink = tint("#000000", .32)
    falls = []
    def crease(label,origin,foot,lip):
        # The valley carries weight. A narrow returning bank can catch light.
        for side,end in (("valley",foot),("lip",lip)):
            if end is None:
                continue
            weight = "contact" if side == "valley" else "fold_edge"
            falls.append((f"A-skirt-{side}-{label}","A-skirt-teal",weight,
                          tuple(thread(origin,end)),valley_ink if side=="valley" else return_ink))
    # Pull the free edge where the curling index actually returns
    # behind it. The hanging edge is straight below the hip.
    hip_edge, hem_edge = train[len(train)//2][-1], train[-1][-1]
    def beyond(p):
        t = (p[1]-hip_edge[1])/(hem_edge[1]-hip_edge[1])
        return p[0] - (hip_edge[0]+t*(hem_edge[0]-hip_edge[0]))
    track = [tuple((a+b)/2 for a,b in zip(*section))
             for section in parts["A-finger-1"].grid]
    for a,b in zip(track,track[1:]):
        if beyond(a)>=0>beyond(b):
            level = a[1]+(b[1]-a[1])*beyond(a)/(beyond(a)-beyond(b))
            break
    else:
        raise ValueError("index misses the free edge")
    bank = len(train[0])-1
    for i,(before,after) in enumerate(zip(train,train[1:])):
        top,bottom = before[bank][1],after[bank][1]
        if top >= level > bottom:
            root = i+(top-level)/(top-bottom)
            break
    else:
        raise ValueError("grip beyond the free edge")
    crease("grip",(root,bank),(min(root+release,len(train)-1),bank-release/5),None)
    # The transverse pull itself is the second edge at the lifted knee.
    lifted = (KNEE_ROOT,KNEE_THREAD)
    crease("knee",lifted,(bend+FALL,knee),None)
    # Both banks of the hip fold drop toward the far shin below the loop.
    tuck = bend+release+release//4
    crease("hip",(tuck,hip),(tuck+release,hip),(tuck+release,hip-2))
    # The transverse tension and the knee drop meet at one material knot.
    tension = tuple(thread((turn,under),lifted))
    # Reserve the broad navy stripe for the placket. Give the folded lining a narrow trim.
    # The free edge at the hip passes behind the palm and over
    # the curling fingers. Let the depth test lift the pen.
    return [("A-skirt-selvedge","A-skirt-teal","free_edge",
             tuple(row[-1] for row in train),CONTOUR_INK),
            ("A-skirt-hem-trim", "A-underskirt", "trim", parts["A-underskirt"].grid[-1], CUFF_NAVY),
            # The free silhouette travels over the far knee. A short
            # tension crease turns beside it and dies before the hem opens.
            ("A-skirt-knee-rim","A-fold-cream","free_edge",
             tuple(r[0] for r in far),CONTOUR_INK),
            ("A-skirt-knee-tension","A-fold-cream","fold_edge",
             tuple(r[1] for r in far[bend-release//3:bend+release//2+1]),FOLD_INK),
            # The underside carries the rim past the turn.
            ("A-skirt-rolled-rim","A-far-reverse","free_edge",
             tuple(r[0] for r in roll),CONTOUR_INK),
            ("A-skirt-far-edge","A-fold-cream","free_edge",
             tuple(r[-1] for r in far),CONTOUR_INK),
            # A contact at the rib and a lighter edge on the open turn.
            ("A-skirt-inner-contact","A-inner-return","contact",
             tuple(r[0] for r in inner),CONTOUR_INK),
            ("A-skirt-inner-lip","A-inner-return","fold_edge",
             tuple(r[-1] for r in inner),FOLD_INK),
            ("A-skirt-far-return","A-far-reverse","contact",
             tuple(r[-1] for r in roll),FOLD_INK),
            ("A-skirt-ridge","A-skirt-teal","fold_edge",
             tension,tension_ink)] + [
        (f"A-skirt-pull-{j}", "A-skirt-front", "fold_edge",
         tuple(row[2*j] for row in apron[8:4*stop]), FOLD_INK)
        # Keep the pull on the first paired thread on the hip side
        # of the lifted station. Leave the crown itself unmarked.
        for j, stop in ((round(APRON_KNEE*(len(apron[-1])-1)/2)+1, 13),
                        (24, 9))
    ] + falls + [
        # The bank facing the hanging loop catches a narrow contact line.
        (name+"-bank",name,"fold_edge",tuple(row[-1] for row in parts[name].grid),FOLD_INK)
        for name,_,_,_ in TUCKS
    ]


class BentArm(SheetPart):
    """The sleeve shades the upper arm until it turns into the light."""
    def faces(self):
        # The third cross section is the elbow. Keep the surface intact
        # and change only the dye on the two intervals under the puff.
        elbow = 2
        end = elbow*2*(len(self.grid[0])-1)
        return [(tri,"#d6aec2" if i<end else fill,owner)
                for i,(tri,fill,owner) in enumerate(super().faces())]


def arm_parts(parts):
    """Follow each cuff out to the elbow, then turn toward the seated hip."""
    result, marks = {}, []
    hip = pelvis_back()

    def cuff(side):
        sleeve = parts["A-"+side+"-cuff"]
        world = sleeve.frame.support().local_to_world
        a,b,c,d = map(world, sleeve.outline)
        # Follow the bottom edge of the cuff, starting just inside its opening.
        x,y = ((a[k]+b[k]+3*(c[k]+d[k]))/8 for k in (0,1))
        # The arm follows the body scale, not the ease of the near sleeve.
        radius = chest()[1]/6 if side=="right" else math.dist(c[:2],d[:2])*.43
        return x, HEIGHT-y, radius

    def row(x,y,z,r,slope):
        # A transverse station. Four intervals will become the finger bases.
        half = r/math.hypot(1,slope)
        return tuple((x+i*half/2, HEIGHT-y-i*half*slope/2, z) for i in range(-2,3))

    def flesh(name, intent, grid, sides=(0,-1), tip=False):
        surface = BentArm if name=="A-arm" else SheetPart
        # Keep light continuous across the palm and knuckles.
        # The exposed arm and hand share cool light reflected from the swell.
        tone = SKIN if name == "A-far-arm" else "#d9dfcd"
        result[name] = surface(name=name, intent=intent, grid=tuple(grid),
                                 front_fill=tone, back_fill=tone)
        for col in sides:
            marks.append((name+"-side"+str(col),name,"contact",
                          tuple(r[col] for r in grid),FOLD_INK))
        if tip:
            marks.append((name+"-tip",name,"free_edge",grid[-1],FOLD_INK))

    x,y,r = cuff("left")
    # Start on the far shoulder depth behind the projecting cuff.
    # The forearm recedes from that rotating support to the resting wrist.
    shoulder_z = parts["A-left-sleeve"].frame.z0
    flesh("A-far-arm", "far arm descending from its sleeve behind the skirt",
          [row(x-2.5*r*t,y+15*r*t,shoulder_z*(1-t)+.186*t,r*(1-.31*t),.16)
           for t in (i/12 for i in range(13))])

    # Continue the binding round the back of the upper arm. Both narrow
    # ends meet the front panel, and the far rim dips below the near rim.
    band = parts["A-right-cuff"]
    a,b,c,d = map(band.frame.support().local_to_world,band.outline)
    def lining(u,v):
        left = tuple(x+u*(y-x) for x,y in zip(a,d))
        right = tuple(x+u*(y-x) for x,y in zip(b,c))
        if v==0 or v==1:
            return left if v==0 else right
        t = math.pi*v
        cross = (1-math.cos(t))/2
        x,y,z = (p+cross*(q-p) for p,q in zip(left,right))
        bow = math.sin(t)
        return (x+.26*(d[0]-a[0])*bow,y+.26*(d[1]-a[1])*bow,z-.14*bow)
    inner = cloth_sheet("A-cuff-lining","shadow inside the near cuff",
                        lining,"#1c263e",1,28)
    result[inner.name] = inner
    marks.append(("A-cuff-far-rim",inner.name,"free_edge",inner.grid[-1],CONTOUR_INK))

    x,y,r = cuff("right")
    ex,ey = x+1.35*r, y+2.8*r
    wy = hip[1]+.74*r
    # The wrist bears on the front of the cloth. Locate the
    # knuckle arch from the direction of the free selvedge at the hip.
    edge = parts["A-skirt-teal"].grid
    a,b = edge[len(edge)//2][-1],edge[-1][-1]
    slope = (b[0]-a[0])/(a[1]-b[1])
    def edge_at(y):
        t = (y-HEIGHT+a[1])/(a[1]-b[1])
        return a[0]+t*(b[0]-a[0]),a[2]+t*(b[2]-a[2])
    # Place the heel across the selvedge. The forearm follows
    # this cloth-relative wrist while the hooked fingers retain their arc.
    wx = edge_at(wy)[0]+.26*r
    wrist_z = edge_at(wy)[1]+.035
    wrist = row(wx,wy,wrist_z,.79*r,.1)
    # Cross sections rotate at the elbow. Recede in open space on the way to the hip.
    arm = [row(x,y,.3,r,-.24), row(x+.87*r,y+1.75*r,.294,1.04*r,-.29),
           row(ex,ey,.286,1.14*r,-.04)]
    for i in range(1,10):
        t = i/10
        arc = math.sin(math.pi*t)
        u,v = lerp2((ex,ey),(wx,wy),t)
        arm.append(row(u-.34*r*arc,v,.286+(wrist_z-.286)*(1-(1-t)**3),
                       r*(1.14-.35*t+.13*arc),.1+.56*arc))
    flesh("A-arm","near elbow bending back toward the seated hip",arm+[wrist])

    # The hand turns outward from the wrist. Its knuckle line carries four fingers.
    ky = wy+2.12*r
    edge_x, edge_z = edge_at(ky)
    # Keep the index base clear of the edge as the arch turns away.
    span = .86*r
    knuckles = row(edge_x+span+.18*r,ky,edge_z+.009,span,.23)
    # The palm narrows in projection as it rolls toward the hooked index.
    # Keep the wrist fixed and turn the arch about its inner bank.
    roll = math.radians(45)
    def turn(rail, angle):
        x0,y0,_ = rail[0]
        c = math.cos(angle)
        return tuple((x0+(u-x0)*c,y0+(v-y0)*c,
                      z-.012*(u-x0)/r*math.sin(angle)) for u,v,z in rail)
    knuckles = turn(knuckles,roll)
    # The thenar pad bridges the wrist and index instead of forming a
    # triangular palm that points away from the cloth.
    middle = tuple(tuple((a+b)/2 for a,b in zip(u,v))
                   for u,v in zip(wrist,knuckles))
    palm = [wrist,middle,knuckles]
    flesh("A-hand","palm turning along the hip",palm,sides=(-1,))
    marks.append(("A-hand-below-thumb","A-hand","contact",
                  (palm[1][0],knuckles[0]),FOLD_INK))
    for i, length in enumerate((1.63,1.87,1.66,1.22)):
        a,b = knuckles[i:i+2]
        digit = [(a,b)]
        for t in (.32,.69,.88,.97,1.):
            # A shared base fans into rounded tips. No ring across a knuckle.
            width = (1-.2*t)*math.sqrt(1-max(0,(t-.87)/.13)**2*.99)
            # The index hooks over the fold first. The others separate
            # from their neighbour by a fraction of one knuckle span.
            fan = i*math.dist(a[:2],b[:2])*.40*t*(2-t)
            dx = r*length*t*(slope-1.43*t)+fan
            dy = r*length*t
            digit.append(tuple((a[0]+(b[0]-a[0])*s+dx,
                                a[1]+(b[1]-a[1])*s-dy,
                                a[2]+(b[2]-a[2])*s-.042*t)
                               for s in ((1-width)/2,(1+width)/2)))
        flesh(f"A-finger-{i+1}", "curled finger hooking around the skirt edge",
              digit, sides=(0,) if i==0 else (-1,) if i==3 else (), tip=True)
    # The thumb pad grows normal to the thenar rail, then curls back
    # toward the index while its heel stays rooted at the wrist.
    heel,index = wrist[0],knuckles[0]
    def pad(t, reach):
        x,y,z = (a+t*(b-a) for a,b in zip(heel,index))
        return (x+reach*(index[1]-heel[1]),
                y-reach*(index[0]-heel[0]), z+.01*reach)
    thumb = [(heel,middle[0]),(pad(.48,.18),pad(.73,.025)),
             (pad(.94,.09),pad(.97,.035))]
    # Round the thumb around the cloth. Both banks leave their
    # shared palm edge and bend together toward the index.
    root, bend, tip = thumb
    thumb = []
    for j in range(13):
        t = j/12
        section = []
        for a,b,c in zip(root,bend,tip):
            control = tuple(2*y-(x+z)/2 for x,y,z in zip(a,b,c))
            section.append(tuple((1-t)**2*x+2*t*(1-t)*y+t*t*z
                                 for x,y,z in zip(a,control,c)))
        thumb.append(tuple(section))
    flesh("A-thumb","thumb resting on the near face of the skirt",thumb,tip=True)
    return result, marks


# ---- the assembly ------------------------------------------------------------------

def build():
    parts = {}
    waist, waist_marks = waist_parts()
    parts.update(waist)
    parts.update(lower_parts())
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
    # Replace the cropped head, its jaw contact, hair and collar as one assembly.
    # `A-head-face` ends its jaw at image y 442 (the crop's own chin), 58 px below where
    # the full figure's chin sits, so it drew a second jaw line across the neck; and
    # `A-hair-sheet` crosses in front of what is chest in this frame, which at crop scale
    # was "in front of the face".  Both are replaced by parts authored for this frame.
    torso = (
             "A-left-sleeve", "A-left-cuff", "A-right-sleeve", "A-right-cuff")
    _pcx, _py = TORSO_ABOUT_XY[0], HEIGHT - TORSO_ABOUT_XY[1]
    for part_name in torso:
        if part_name not in inherited_parts:
            continue
        part_ = inherited_parts[part_name]
        inherited_parts[part_name] = (scale_sheet(part_, TORSO_SCALE, _pcx, _py,
                                                  TORSO_ABOUT_XY[1])
                                      if isinstance(part_, SheetPart)
                                      else scale_planar(part_, TORSO_SCALE, _pcx, _py))
    # Construct the tie on this collar after it is placed in the full figure.
    tie, tie_marks, meta["bow"] = ribbon.build(
        scale_about_xy(LAYOUT["collar_left"]), scale_about_xy(LAYOUT["collar_right"]),
        HEIGHT, BOW_MAGENTA, BOW_REVERSE, BOW_DARK, CONTOUR_INK)
    inherited_parts[tie.name] = tie
    inherited_marks.extend(tie_marks)
    for dropped in ("A-visible-neck-skin", "A-head-face", "A-hair-sheet", "A-collar-left", "A-collar-right"):
        inherited_parts.pop(dropped, None)
    # The full blouse replaces the old cropped panels and their internal hems.
    same_garment = {"A-bodice-upper", "A-bodice-continuation", "A-derived-waist-band"}
    for name in same_garment:
        inherited_parts.pop(name)
    inherited_marks = [m for m in inherited_marks
                       if m[1] not in ("A-visible-neck-skin", "A-head-face", "A-hair-sheet",
                                       "A-collar-left", "A-collar-right")
                       and m[1] not in same_garment]
    parts.update(inherited_parts)
    shirt, shirt_marks = blouse(parts)
    parts[shirt.name] = shirt
    headwear, rim_marks = hat.build(
        LAYOUT["hat_center"], LAYOUT["hat_radius"], LAYOUT["hat_roll"], LAYOUT["hat_tilt"],
        HEIGHT, (BRIM_TEAL, HAT_NAVY, HAT_CROWN, PUFF_PINK, HAT_UNDER))
    parts.update(headwear)
    parts.update(head_parts(tie.anchors["pin"][0]))
    eyes = eye_parts()
    lash_marks = eyes.pop("_lash_marks")
    parts.update(eyes)
    hair, hair_marks = hair_parts(headwear["A-hat-brim-under"].grid[0],parts["A-right-cuff"])
    parts.update(hair)
    arm, arm_marks = arm_parts(parts)
    parts.update(arm)
    marks = (shirt_marks + rim_marks + list(inherited_marks) + list(hair_marks) + list(arm_marks)
             + lap_marks(parts) + list(lash_marks) + list(waist_marks)
             + [nose_mark()])
    # Let the two tips shed ink as they narrow. Each bank may take
    # at most a quarter of the projected span, centred on its own edge.
    pressure = {}
    for key in ("A-hair-wisp", "A-hair-loop","A-hair-brow-fan","A-hair-brow-fine"):
        offsets = []
        for left, right in hair[key].grid:
            span = math.dist(left[:2], right[:2])
            half = min(LINE_POLICY["hair_edge"][1], span/4)/2
            offsets.append(tuple((b-a)*half/span for a,b in zip(left[:2],right[:2])))
        for bank in ("outer","inner"):
            pressure[key+"-"+bank] = tuple(offsets)
    return dict(parts=parts, sheet_marks=tuple(marks), pressure=pressure, field=tuple(field()), washes=washes(), lights=stream_lights(), meta=meta)


OBJECTS = {
    "hat-brim": (["A-hat-brim-under", "A-hat-brim-top", "A-hat-binding", "A-hat-band"],
                 "the wide brim: teal underside near the camera, navy top face beyond"),
    "hat-crown": (["A-hat-crown"], "the crown standing on the brim"),
    "hat-puff-top": (["A-hat-puff-top"], "the pink cluster at the crown's back"),
    "hat-puff-right": (["A-hat-puff-right"], "the pink cluster on the brim's right"),
    "ear": (["A-near-ear"], "near ear joining cheek and nape"),
    "hair-back": (["A-hair-back"], "the hair mass behind the head"),
    "hair-bangs": (["A-hair-bangs","A-hair-temple","A-hair-brow-fan","A-hair-brow-fine","A-hair-brow-sweep"], "forehead locks over the temple fall"),
    "hair-falls": (["A-hair-fall-left", "A-hair-fall-right",
                    "A-hair-fall-left-shade", "A-hair-fall-right-shade","A-hair-fall-right-rim"],
                   "the lit and shaded sides of the temple fans"),
    "hair-locks": (["A-hair-lock-left", "A-hair-lock-right","A-hair-underlock"],
                   "the cheek curls and the inner sweep by the elbow"),
    "hair-streamer": (["A-hair-streamer","A-hair-wisp","A-hair-loop"],
                      "the long sweep dividing into two curling tips"),
    "hair-curl": (["A-hair-curl-left"], "the curl the shorter fall ends in"),
    "face": (["A-face"], "the face field"),
    "neck": (["A-neck"], "one neck from the near jaw to the placket"),
    "eye-left": (["A-eye-left", "A-iris-left", "A-iris-deep-left", "A-pupil-left",
                  "A-glint-left"],
                 "the left eye: sclera, iris, its shade, pupil, catchlight, lash and lid"),
    "eye-right": (["A-eye-right", "A-iris-right", "A-iris-deep-right", "A-pupil-right",
                   "A-glint-right"],
                  "the right eye: sclera, iris, its shade, pupil, catchlight, lash and lid"),
    "sockets": (["A-socket-left", "A-socket-right"], "skin around the upper globe"),
    "lower-lids": (["A-lower-lid-left", "A-lower-lid-right"], "skin resting against the lower globe"),
    "upper-lids": (["A-upper-lid-left", "A-upper-lid-right"], "the skin carried forward by the descending lids"),
    "lashes": (["A-lash-left", "A-lash-right"], "the weighted upper lashes"),
    "brows": (["A-brow-left", "A-brow-right"], "the eyebrows"),
    "mouth": (["A-mouth"], "the mouth"),
    "collar": (["A-collar-left", "A-collar-right"],
               "the sailor collar: two leaves cut for this frame's neck opening"),
    "bodice": (["A-bodice-upper", "A-blouse-fall-far", "A-blouse-fall-near"],
               "fitted blouse and loose fronts above the belt"),
    "waist": (["A-waist-band","A-waist-wing"], "the gathered band at the waist, laid over the blouse"),
    "left-sleeve": (["A-left-sleeve", "A-left-cuff"], "one puff sleeve and its navy cuff"),
    "right-sleeve": (["A-right-sleeve", "A-right-cuff", "A-cuff-lining"], "the other puff sleeve and cuff"),
    "chest-bow": (["A-bow-ribbon"], "a folded bow attached between the collar leaves"),
    "arm-left": (["A-arm"], "her left arm out of the viewer-right cuff"),
    "arm-right": (["A-far-arm"], "her right arm from the viewer-left cuff behind the skirt"),
    "hand-left": (["A-hand", "A-thumb", "A-finger-1", "A-finger-2", "A-finger-3",
                   "A-finger-4"],
                  "her visible left hand: palm, thumb and four separately outlined fingers"),
    "skirt-front": (["A-skirt-front"], "the cream skirt over her knees"),
    "skirt-folds": (["A-fold-cream", "A-fold-mint", "A-fold-shadow"],
                    "the pale far facing and two shaded tucks"),
    "skirt-teal": (["A-skirt-teal"], "the deep-teal fold behind the skirt at her left"),
    "underskirt": (["A-underskirt"], "the cool reverse under the bound edge"),
    "far-return": (["A-far-reverse","A-inner-return"],"the outer hem rolling back below the far knee"),
}

FIELD = "A swell and two currents behind the seated knees."


def declared_parts() -> set:
    return {part for parts, _why in OBJECTS.values() for part in parts}
