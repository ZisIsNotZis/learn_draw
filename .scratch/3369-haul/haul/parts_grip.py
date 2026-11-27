"""The two hands that hold the load: hook grips, drawn in the slab's own frame.

Why this file exists. Every cold read from r0 to r5 said some form of "the hands look laid on the
edge". Measured, that was geometry, not shading: each r5 palm was an upright blob standing ON the
slab's lower edge, with four short strokes on its outboard side and a thumb sticking away from the
load. Nothing in that construction crossed the edge, so nothing could enclose it.

What a hook grip has to show, and the only way to show it at 26 px per hand:

    the hand CROSSES the slab's contour — part of it on the face, part of it over the lower edge,
    on the load's own side band, and the two parts joined by a visible turn at the contour;
    the fingers are on the LOAD's side of the edge, gripping inward, not out in the air;
    the thumb presses the face, because an open hand holds its thumb up.

The construction that failed, and why it is recorded here. The first r6 attempt drew five separately
inked pieces per hand — four finger capsules, a palm tip, a heel, a thumb. At this scale each piece is
18–24 px long and `cel` inks every one of them at 1.5 px, so the ink of one finger met the ink of the
next and the whole hand rendered as one dark lump with two pale flecks in it. Measured on the render:
the two "phalanx" bars came out as 2 px ticks between two black edges. A grip cannot be read through
its own outlines. So the hand is now ONE inked silhouette — the shape that crosses the edge — and
every internal division is a fill-only notch drawn inside it, with no ink of its own. Ink belongs to
the outline of a thing, not to its facets.

UNITS, the second defect this file paid for. A station on the slab can be named as a fraction u in
0..1 or as a centimetre offset along the spine. Mixing them is silent: a 1.2 cm offset added to u
moved a bar 176 cm and drew it off the sheet as a thin streak, and the build stayed green because
every number was "valid". So there is exactly ONE placement primitive, `ACROSS`, whose first argument
is CENTIMETRES along the spine and whose second is CENTIMETRES across the slab's width measured FROM
THE DRAWN LOWER EDGE. No call site here touches u except to pass the grip station itself.

THE THIRD DEFECT, r7, and the reason this file's datum changed. Through r6 every point in a hand was
placed at `W.SLAB_HALF` (12.08 cm) from the spine, because that is the slab's nominal half-width. The
drawn silhouette is not that width: it is pinched 13 % at each grip station, so the drawn half-width
there is 10.82 cm (A) and 10.73 cm (B). Every part of every hand therefore sat 3.3 cm — 8.6 px — on
the FACE side of the edge it was supposed to hook over. Two cold readers of r6 measured exactly that
and said it in their own words: "the hands are drawn below the board's lower silhouette", "a 2 px
gap", "adjacency, not wrap". They were right, and the fix is not another hand: it is that a grip datum
which is not the drawn edge cannot hold anything. `ACROSS` now reads `W.half_width(u)`, the same
profile the face is drawn from, so the hands and the load cannot disagree.

Nothing here types a paper coordinate: everything is world centimetres in the slab's frame, and
`cel.piece` converts once. If the slab moves, the hands move with it — the r0 defect (a hand 12 cm
into the air) cannot come back without build-haul.py's contact probe failing first.
"""
import math

from . import swatch as P
from . import world as W
from .cel import smooth
from .figure import ink, shade

SKIN = P.SKIN
LEN = math.hypot(W.SLAB_BOT[0] - W.SLAB_TOP[0], W.SLAB_BOT[1] - W.SLAB_TOP[1])   # 147.2 cm

# The palm's depth, per carrier: nearer than the load's nearest own piece (20.4) and nearer than
# the carrier's own sleeve (a_arm 32.0, b_arm 24.0). build-haul.py checks both against this dict and
# refuses to write a report if either is violated; the numbers are here rather than inline so the
# check and the drawing cannot drift apart.
GRIP_DEPTH = {"a": 33.6, "b": 25.6}

# The hand's two across-the-load dimensions, in cm, named once so `hand()` and `hand_span()` cannot
# disagree: the palm's heel this far up the face past the drawn edge, and the fingertips this many
# side-band widths past it. See `hand()` for the
# measurements that fixed both numbers.
# R19 (r8): 1.55 -> 1.02. The tips were reaching 6.1 px past the 11 px side band on BOTH hands, so
# 33 px at A and 58 px at B of skin were drawn over bare background with no load beneath it. Both
# cold readers of r7 named that as their single weakest thing, in their own words: "a lobe hanging
# free in the air", "a claw poking the near edge". Measured here at 1.55 vs 1.02: floating skin
# 33/58 px -> 0/0 px, with the skin still straddling the edge (face 141, band 76). The 1.55 was
# added in r7b for a different reason - to clear the wrist out from under the cuff - and it did
# that by pushing the fingers off the load. A fingertip that has nothing under it cannot read as a
# grip at any size.
HEEL_CM = -5.40
TIP_BANDS = 1.02


def frame(u):
    """The slab's local frame at fraction u: centre, unit along-axis, unit down-width.

    Both units are world centimetres, so everything below is computed in the slab's own frame. A
    hand that disagrees with the slab about which way is down is the r0 bug.
    """
    du = 0.01
    a = W.slab_spine(max(0.0, u - du))
    b = W.slab_spine(min(1.0, u + du))
    tx, ty = b[0] - a[0], b[1] - a[1]
    ln = math.hypot(tx, ty) or 1.0
    along = (tx / ln, ty / ln)
    c = W.slab_spine(u)
    lo = W.slab_point(u, +1)
    down = (lo[0] - c[0], lo[1] - c[1])
    ln = math.hypot(*down) or 1.0
    return c, along, (down[0] / ln, down[1] / ln)


def ACROSS(u, da_cm, across_cm):
    """A world point: `da_cm` centimetres along the spine from station u, `across_cm` ACROSS the slab
    measured from the DRAWN lower edge (0 = the edge, negative = on the face, positive = past it).

    The single placement primitive, so no call site can mix a fraction with a centimetre, or the
    nominal half-width with the drawn one. See this file's docstring for what the wrong datum cost.
    """
    uu = min(1.0, max(0.0, u + da_cm / LEN))
    c, along, down = frame(uu)
    d = W.half_width(uu) + across_cm
    return (c[0] + down[0] * d, c[1] + down[1] * d)


def _poly(cel, name, pts, depth, fill, **kw):
    """Emit one piece from WORLD points. `cel.piece` converts world -> paper itself."""
    cel.piece(name, [(float(x), float(y)) for x, y in pts], depth, fill, **kw)


def hand_span(tag):
    """The hand's extent ACROSS the load at its own grip station, in cm from the DRAWN edge:
    (most-face-ward, most-past-the-edge). build-haul.py refuses to write a report unless the first is
    negative and the second positive — i.e. unless the skin is on both sides of the contour.

    Derived from the same numbers `hand()` draws with, not retyped, so the assertion cannot drift
    away from the picture it is about.
    """
    band = W.SIDE_PX / W.SCALE
    return (HEEL_CM + 0.55, band * TIP_BANDS)


def hand(cel, tag, u, base, mirror=+1.0, tone=SKIN):
    """One carrier's hand hooking over the slab's lower edge at station u.

    `base` is the depth of the hand: it must be nearer than the slab's nearest own piece (the
    ticking stripe at 20.4) and nearer than the figure's sleeve, or the grip is cut by its own arm.
    A uses 33.6 (sleeve 32.0), B uses 25.6 (sleeve 24.0) — checked by build-haul.py's contact probe.

    `mirror` is +1 when the arm reaches the hand from the -along side (A, up the flight) and -1 when
    it comes from the +along side (B, down the flight). It decides which side the wrist is on, and
    therefore which way the thumb lies.
    """
    band = W.SIDE_PX / W.SCALE          # the side band on paper, in cm (~4.2)
    sgn = -1.0 * mirror
    # geometry, in centimetres of the slab's frame. A hand is 13 cm across the knuckles and 9 cm
    # from wrist to fingertip: at 2.6 px/cm that is 34 x 23 px, which is the SMALLEST a grip can be
    # drawn here and still hold four fingers, a knuckle line and a thumb. The first version of this
    # silhouette was 8.8 x 6.6 cm (23 x 17 px) and rendered as a fleck at 1:1 — the reader could see
    # something brown at the edge but not a hand. These two numbers are the whole of that fix.
    # R18c: what the palm's reach up the face is FOR. Measured on the r7b/r7c renders at B's grip
    # (column dumps at x=406/412/420): the load's pale face ended at y=357, then 10 px of his own
    # sleeve at 359-368, then the hand at 369. The hand was already geometrically at the drawn edge
    # and still read as hanging below it, because his sleeve is drawn in front of the load (depth 24
    # vs 20) and covered the edge it grips. So the palm has to reach up the face far enough to show
    # skin ABOVE the cuff: the hand is the nearest thing in the picture, and wherever it overlaps the
    # sleeve it wins — the fix is to give it something to overlap. 5.40 cm is 14 px of palm on the
    # pale face past the contour.
    across_heel = HEEL_CM               # the palm's heel, this many cm up the face past the contour
    # R18d: -7.60 and -6.30 were both TRIED and REJECTED. Reaching further up the face did expose skin
    # above B's cuff, but at A it turned the hand into a narrow spike with a separate oval thumb
    # above it (measured on r7d/r7e at 5x: finger clusters only 6 px apart in x, so the mitt's 13 cm
    # of knuckle width collapsed to a sliver). The width available to the hand is bounded by the
    # slab's pinch at the grip station, so "reach further onto the face" is not a free parameter.
    # -5.40 keeps a readably wide mitt at both grips. Recorded because it is the obvious next thing
    # to try, and it does not work.
    # R18b (r7b) argued for 1.55 bands: at 1.02 the fingertips cleared the edge by only 2-3 px and
    # the sleeve, whose tube ends at a wrist inside the palm, covered the sliver — so the hand read
    # as hanging below its own cuff. R19 (r8) measured what 1.55 cost: the tips then ran 6.1 px
    # PAST the side band, i.e. 33 px at A and 58 px at B of skin with bare background under it, and
    # both blind readers of r7 called exactly that out. The cuff problem is real but its fix is not
    # more fingertip: it is that the wrist sits inside the palm at `across_heel + 0.55`, so the
    # palm's own mass is what clears the sleeve. 1.02 keeps every tip pixel on the load's band.
    across_tip = band * TIP_BANDS       # the fingertips, past the contour, on the side band
    wide = 6.55                         # half the hand's width along the slab (13.1 cm)

    def GRIP(da_cm, across_cm):
        """Contour-relative placement on the slab's DRAWN lower edge. The only conversion, so the
        hand cannot drift off the edge by a datum error (which is what r6 did)."""
        return ACROSS(u, da_cm, across_cm)

    # 1. THE HAND: one silhouette crossing the contour. Its edge on the load's side bulges out past
    #    the contour onto the side band, so the hand is visibly on BOTH sides of the line.
    #
    #    R16a: a four-lobed scallop along that edge (four fingertips in the OUTLINE) does not read
    #    as four fingers at 2.6 px/cm, because 13 cm of hand / 4 = 8 px per finger, which renders as
    #    a rake. The previous slice recorded the same ceiling from the other side: "hands below
    #    ~30 px read as a ladder". So the fingers are NOT in the silhouette. The silhouette is a
    #    closed mitt (what a hand holding something actually silhouettes as).
    #    R17b: three lobes, not four. Measured on the render, one smooth bulge read as a mitten cuff
    #    and four lobes as a rake; three is 11 px each at this scale, the only count that can carry
    #    fingers in the outline without either collapsing or combing. The notches between them are
    #    the load's own band colour coming up between the fingers.
    outline = [GRIP(sgn * wide * 1.02, across_heel + 0.55)]        # wrist corner, face side
    lo, hi = -sgn * wide * 0.86, sgn * wide * 0.72                 # the index and little finger
    for i in range(3):
        a = lo + (hi - lo) * (i + 0.5) / 3.0
        step = (hi - lo) / 3.0
        outline += [GRIP(a - step * 0.46, across_tip - 0.75),
                    GRIP(a - step * 0.16, across_tip),
                    GRIP(a + step * 0.16, across_tip),
                    GRIP(a + step * 0.46, across_tip - 0.75),
                    GRIP(a + step * 0.50, across_tip - 1.45)]
    outline += [GRIP(sgn * wide * 0.86, across_tip - 2.05)]        # back to the contour
    _poly(cel, f"{tag}-hand", smooth(outline, 3), base + 0.40, tone,
          shade=shade(tone, 0.86), ink=ink(tone))

    # 2. the knuckle band: one value step across the hand at the contour, where the fingers bend
    #    over the edge. Two short grooves were tried first and rendered as two crossing scratches —
    #    at 2.6 px/cm an 0.55 cm stroke is 1.4 px wide, so a groove is a line, and two lines inside
    #    a 34 px mitt read as damage to the hand, not as fingers. One band states the same fact
    #    (this is where the hand folds) without drawing anything thinner than it can carry.
    _poly(cel, f"{tag}-knuckle-band",
          [GRIP(-sgn * wide * 0.95, -1.55), GRIP(sgn * wide * 1.05, -0.55),
           GRIP(sgn * wide * 0.98, across_tip * 0.35),
           GRIP(-sgn * wide * 0.90, across_tip * 0.02)],
          base + 0.42, shade(tone, 0.70), ink=None)

    # 3. the knuckle line: one darker band across the hand at the contour, where the fingers bend.
    #    This is the mark that says the hand is wrapped, and it is on the load's edge, so it also
    #    states where the edge is.
    k = [GRIP(-wide * 0.90, -1.95), GRIP(wide * 0.95, -1.85),
         GRIP(wide * 0.92, -0.55), GRIP(-wide * 0.88, -0.65)]
    _poly(cel, f"{tag}-knuckles", k, base + 0.44, shade(tone, 0.72), ink=None)

    # 4. the shadow the hand throws on the side band, under the fingers: one soft wedge that follows
    #    the fingertips. It is what makes the hand sit ON the load rather than in front of it.
    sh = [GRIP(-wide * 1.02, across_tip + 0.05), GRIP(wide * 1.02, across_tip + 0.05),
          GRIP(wide * 1.10, across_tip + 1.05), GRIP(-wide * 1.10, across_tip + 1.05)]
    _poly(cel, f"{tag}-grip-shadow", sh, base + 0.10, shade(P.MATTRESS_EDGE, 0.58), ink=None)

    # 5. the thumb, on the face, on the wrist's side, as its own inked piece: a capsule lying along
    #    the slab toward the edge, tapering to a nail. This is the one part of a grip an open hand
    #    cannot have, and it is drawn over the load's face so the hand is continuous with the thing
    #    it holds. R17b: it is NOT merged into the palm. Merged, the two together were one 34 px
    #    lozenge — "a smooth brown blob at the edge", which is the r5 reading with better geometry.
    #    Separated by its own outline, the thumb states which side of the edge the force comes from.
    #    Geometry: it starts at the palm's far corner on the wrist's side and runs IN ALONG the slab
    #    (toward -sgn, i.e. over the load), which is the direction a thumb lies when the fingers are
    #    hooked over the far edge. Pointing it outward would draw a hitchhiker.
    #    R17c: the first version started 0.9 cm clear of the palm and read as a separate brown pill
    #    above the hand — the "unnameable debris" defect, third appearance in this slice. A thumb is
    #    attached: it now starts INSIDE the palm's own silhouette and is only distinguishable past
    #    the palm's edge, which is also physically true.
    th = [GRIP(sgn * wide * 0.80, across_heel + 0.15),
          GRIP(sgn * wide * 1.12, across_heel - 1.20),
          GRIP(sgn * wide * 0.62, across_heel - 1.90),
          GRIP(sgn * wide * 0.30, across_heel - 0.55)]
    _poly(cel, f"{tag}-thumb", smooth(th, 2), base + 0.46, shade(tone, 1.06), ink=ink(tone))
    n = [GRIP(sgn * wide * 0.66, across_heel - 1.62),
         GRIP(sgn * wide * 0.86, across_heel - 1.22),
         GRIP(sgn * wide * 0.46, across_heel - 1.30)]
    _poly(cel, f"{tag}-nail", smooth(n, 2), base + 0.48, shade(tone, 1.30), ink=None)

    # the wrist: the hand's outer corner on the face side, where the sleeve must stop. The arm is
    # solved to THIS point, which is what stops the hand and the sleeve being two objects that
    # almost meet — the r5 "mitten beside the slab" defect.
    # R17d: the wrist point is INSIDE the palm's own silhouette, at the heel's top, not 1.6 cm
    # above it. The first version put it just outside, so the sleeve's 3.1 cm-radius tube ended
    # above the palm and its mass hid the upper half of the hand. The hand is nearer in depth than
    # the sleeve, so placing the sleeve's end within the hand's outline makes the hand draw over it,
    # which is what a wrist looks like from in front.
    wrist = GRIP(sgn * wide * 0.45, across_heel + 0.55)
    # R18: the hand's extent ACROSS the slab, in cm from the drawn edge, so build-haul.py can assert
    # that the silhouette genuinely straddles the contour instead of trusting the construction. The
    # reader-visible fact this encodes is "skin above the edge and below the edge", which is what
    # "hooked over it" means; if either side collapsed to zero the grip would be laid on again.
    return dict(wrist=wrist, wrist_px=W.paper(*wrist), base=base,
                across_span=(across_heel, across_tip))
