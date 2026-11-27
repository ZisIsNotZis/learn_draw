"""The load: one mattress on edge, carried down the flight between two pairs of hands.

What makes a pale slab read as a mattress rather than a plank, a sheet of plasterboard or a door —
in the order this frame checks them, each a drawing decision and not a wish:

1. **Both ends are round.** The slab is built the way a limb is built here: a bent spine with a
   half-width per station and full round end caps, so the silhouette is a capsule. Any four-corner
   outline gives square ends, and a square-ended pale slab is a board. (Build 3 drew exactly that,
   plus a band that overshot the end and hung past it as a flap. Both defects came from describing
   the shape with corners instead of a spine.)
2. **It sags between the grips.** The spine droops 3.6 cm at mid-span, so the shape's own centre
   line is a curve. A straight slab between two hands reads as a stretcher.
3. **It is thicker than a board.** 18.8 cm at 2.6 px/cm is 49 px — a third of a torso — and the
   near-side band below the face is drawn as a separate darker capsule 3 cm lower, which is what
   turns a shape into a solid seen slightly from above.
4. **One line on the face.** A ticking stripe along the length, ending short of both caps, plus a
   tag near one end. Two marks; at this scale a pattern is noise.
5. **It is turned relative to the flight.** Its axis runs from A's hands to B's, at a shallower
   angle than the rail, so its lower edge crosses the rail line. That crossing is the verb.
"""
import math

from . import swatch as P
from . import world as W
from .cel import sharp, taper
from .figure import shade


# R15: how much of the slab's SIDE should show below the face, in paper pixels. The slab is 24.2
# cm = 63 px thick and the camera is nearly edge-on, so the side is a narrow strip: 11 px is
# about a sixth of the thickness. Large enough that a reader sees the object has a depth, small
# enough that it does not become a second pale mass (the doorway slice's "second pier" failure).
SIDE_PX = 11.0
SIDE_DROP_C = SIDE_PX / W.SCALE        # world cm; smaller world y is lower on paper, which is
#   the reader's side of the slab (`_normals` orients the same way). The band is one face-depth
#   behind so the face's own ink still draws the contour and the side shows as a strip below it.


def spine(n=16):
    """The slab's centre line, sagging between the two grips. A point per station, used by every
    element so the face, the band and the stripe cannot disagree about where the slab is."""
    half = math.hypot(*W.THICK) / 2.0
    out = [W.slab_spine(i / n, n) for i in range(n + 1)]
    return out, half


def _normals(line):
    """The spine's unit normal at each station, consistently oriented (down-paper = the reader's
    side), so every element laid out on the face agrees about which way is up."""
    out = []
    for i, p in enumerate(line):
        a = line[max(i - 1, 0)]
        b = line[min(i + 1, len(line) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(tx, ty) or 1.0
        nx, ny = -ty / ln, tx / ln
        if ny < 0:
            nx, ny = -nx, -ny
        out.append((nx, ny))
    return out


def load(cel):
    line, half = spine()
    # R18 (r7): the pinched-and-bulged width profile moved to world.half_width(), because the hands
    # have to be placed on the edge this function DRAWS, and they were not: they used the constant
    # SLAB_HALF while the drawn half-width here is 10.8–14.0 cm. Two cold readers of r6 measured the
    # consequence as a 2–7 px air gap between each hand and the slab. One profile, two consumers.
    n = len(line) - 1
    widths = [W.half_width(i / n) for i in range(len(line))]    # seen from above. Drawn first so the face covers its upper part, which is what makes the joint
    # a silhouette edge rather than a painted line.
    # R13: the band ran the full length with its own round caps, so at both ends it stuck out past
    # the face as a pale flap — visible at B's end as a second edge below the load. A band is the
    # slab's thickness SEEN from one side: it must stop short of both rolls, so the face's own cap
    # closes the silhouette and the band only fills the straight part.
    # R15: why the earlier band showed almost nothing. It was 3 cm below the spine with half-width
    # 0.94 * half, i.e. a capsule 0.06 * 63 = 4 px narrower than the face and only 3 cm = 8 px
    # lower, at depth 19.4 while the face (20) and its shade cell (20.12) are in front. Measured on
    # r3: 295 px of the band's colour survive, all in one short stretch mid-slab, and no reader of
    # r0-r3 could see a side at all — they read "zero thickness, flat parallel edges".
    # The band is now the face's own capsule TRANSLATED down by SIDE_PX with the same widths, so
    # every part of it that shows is exactly SIDE_PX of side face: a strip under the slab's lower
    # edge that follows the sag, the bulge and both round ends, and is cut by the face where the
    # face is. Same one description of the shape, one number of visible depth.
    lower = [(x, y - SIDE_DROP_C) for x, y in line]
    cel.piece("load-side", taper(lower, widths, 1.0, 1.0),
              W.D["load_side"] - 0.5, P.MATTRESS_EDGE, ink=shade(P.MATTRESS_EDGE, 0.34))
    # the face itself: a bent capsule, ink in the slab's own dark edge so its silhouette is drawn
    # once and the engine cuts it against the hands
    cel.piece("load-face", taper(line, widths, 1.0, 1.0), W.D["load"], P.MATTRESS,
              shade=shade(P.MATTRESS, 0.95), ink=shade(P.MATTRESS_EDGE, 0.45))
    # the ticking stripe: a thin band along the face, inset from both caps so it cannot be read as
    # an edge. Two points per station, offset across the spine by a fixed fraction of the half-width.
    # R14: the stripes were offset by a CONSTANT `half` in y only, so they ran as straight rails
    # across a surface that now bulges and pinches — the strongest remaining "board" cue, because a
    # printed line on a rigid panel is exactly what a constant offset looks like. Ticking is printed
    # ON the cloth, so it has to be laid out in the surface's own frame: at each station, the local
    # normal times that station's own half-width. Then the line bows and pinches with the fabric.
    normals = _normals(line)
    band = []
    n = len(line)
    for i in range(2, n - 2):
        x, y = line[i]
        nx, ny = normals[i]
        w = widths[i] * 0.30
        band.append((x + nx * (w + 1.1), y + ny * (w + 1.1)))
    for i in reversed(range(2, n - 2)):
        x, y = line[i]
        nx, ny = normals[i]
        w = widths[i] * 0.30
        band.append((x + nx * (w - 1.1), y + ny * (w - 1.1)))
    cel.piece("load-band", sharp(band), W.D["load"] + 0.4, P.MATTRESS_BAND, ink=None)
    # R12: a second ticking line, lower on the face. One line plus seams read as a rolled sail;
    # two parallel lines along the length are what a striped ticking looks like, and ticking is
    # the single strongest "this is a mattress" cue after the round ends.
    def stripe(offset, w=1.0):
        """A closed thin band along the face at `offset` in half-widths, inset from both caps.

        Same rule as the first band: the offset is in the surface's frame, at each station's own
        width, so the two stripes stay parallel to the face as it bulges. A stripe at a constant
        offset would cross the fabric it is printed on.
        """
        idx = range(2, len(line) - 2)
        up, down = [], []
        for i in idx:
            x, y = line[i]
            nx, ny = normals[i]
            d = widths[i] * offset
            up.append((x + nx * (d + w), y + ny * (d + w)))
            down.append((x + nx * (d - w), y + ny * (d - w)))
        return up + down[::-1]

    cel.piece("load-band-2", sharp(stripe(-0.30, 0.9)), W.D["load"] + 0.4,
              P.MATTRESS_BAND, ink=None)
    # R5: a pale capsule with one stripe was read as a board, a door, or a rolled rug. Three
    # quilt lines running ACROSS the slab are the cheapest cue that it is a stuffed textile: a
    # board cannot have seams across its face, and a mattress always does. They are drawn at the
    # same depth as the face, a shade darker, and stop short of both edges.
    for i, u in enumerate((0.30, 0.52, 0.74)):
        cx, cy = W.slab_spine(u)
        a = W.slab_point(u - 0.0035, +0.97)
        b = W.slab_point(u - 0.0035, -0.97)
        c = W.slab_point(u + 0.0035, -0.97)
        d = W.slab_point(u + 0.0035, +0.97)
        cel.piece(f"load-quilt-{i}", sharp([a, b, c, d]), W.D["load"] + 0.35,
                  shade(P.MATTRESS, 0.80), ink=None)
    # R1: the tag is gone. At 2.6 px/cm it was 17 x 8 px of warm grey on the face, and no reader
    # named it as a label: one called it "a proud edge/handle", another "a small object on the load,
    # and I cannot say what it is". A mark that cannot be named is noise on the one mass the frame
    # needs read as a single object. The quilt seams and two stripes do the ticking on their own.


def anchors():
    line, half = spine()
    return dict(top_end=W.SLAB_TOP, bottom_end=W.SLAB_BOT, thickness=W.THICK,
                sag=W.SAG, half=round(half, 2), spine_end=line[-1], spine_start=line[0])
