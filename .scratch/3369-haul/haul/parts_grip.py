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
# side-band widths past it.
HEEL_CM = -5.40
# R25 (r13): the wrist station, in units of `wide`, moved out to where the spec says the palm ends.
# See `hand()` for the measurement; 0.45 -> 0.95 puts the hand's outline span at 1.95 half-widths
# = 12.8 cm = 33 px, i.e. the 34 px the file has always claimed, instead of 24.7 px.
WRIST_P = 0.95
# R24 (r12) -- A NEGATIVE RESULT, and the reason this number is 1.02 and not 0.62.
#
# The hypothesis was: the side band's outer silhouette is 4.23 cm from the drawn edge (SIDE_PX 11 px
# at 2.6 px/cm) while the fingertips at TIP_BANDS 1.02 reached 4.32 cm, so the skin replaced the
# band's ink exactly and no load colour survived outside the fingers. If true, shortening the tips to
# 0.62 (2.62 cm, i.e. 1.6 cm inside the band) would leave band colour outside the hand and make the
# grip read as wrapped.
#
# MEASURED on the built r12a against r11, with the band mask and the same windows:
#     columns with band colour visible BELOW the hand -- A 65% -> 71%, B 56% -> 48%
#     hand columns, the reader-described test (face above AND below the skin) -- A 24% -> 24%,
#                                                                              B 24% -> 24%
# So the band was already visible outside the hand at both grips (65% and 56% of columns), the
# hypothesis was false, and shortening the fingers only made B's grip weaker. The premise was wrong
# because the palm sits 5.40 cm UP THE FACE, so the band shows under the hand no matter how long the
# fingers are -- the tips were never what was covering it.
#
# This is recorded rather than deleted because it is the same class of error this slice keeps making:
# a plausible geometric story that survives arithmetic and dies on a measurement. The fix for the
# grip was never the fingertips: it was that no part of either hand lay past the load's lower
# silhouette, so the hand was in front of a surface rather than around an edge -- see `hand_under`.
TIP_BANDS = 1.02
# R26: how far the whole hand hangs BELOW the load's drawn lower silhouette, in cm. This is the one
# number r0-r13 lacked as a measured value, and it is why silhouette tuning never changed the reading. Measured on the shipped r13 with `probe_under.py`: at A the skin's lowest
# rows are face / stripe / tab, i.e. the hand is drawn on the FACE, entirely above the side band's
# upper outline; at B the skin is surrounded by band colour above and below it. In both cases no skin
# pixel is ever on the far side of the load's lower contour, so "the hand crosses the edge" was a
# property of the report's `across_span` arithmetic, not of the picture. A hook is only a hook if the
# fingers are visible past the contour. 2.6 cm is 6.8 px: above the 1.5 px ink, below the point where
# the mitt starts to read as a separate brown pellet hanging in air (r8 measured that at ~9 px of
# overhang, the "lobe hanging free" both r7 readers named).
HOOK_DROP = 2.6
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
    (highest point on the load, lowest point of the hand).

    R26: the OLD version of this function returned (-4.85, +4.32) and build-haul.py asserted that the
    pair straddles zero, i.e. that skin exists on both sides of the contour. r13 passed that check while
    MOST of each hand still had load colour above it and below it (`probes/hand_support.py`: A 264 of
    417 skin px, B 288 of 544), because "on both sides of the drawn edge" and "occluding the edge" are
    different facts: the drawn edge is the lower edge
    of the FACE, and the side band continues below it. So the assertion certified the wrong thing. It
    is now stated in terms of the load's OUTER silhouette (face edge + side band), which is what the
    eye sees as the object's boundary: the fingertips must be inside it and the palm outside it.
    """
    band = W.SIDE_PX / W.SCALE
    return (FINGER_ON, band + PALM_BELOW + 1.9)


# ==============================================================================================
# R26: THE HAND GOES UNDER THE LOAD. This is the construction that replaces the hook.
#
# Why, in measurements rather than taste. `probes/hand_support.py` walks the skin components of the
# shipped r13 and asks, per pixel, whether the load has colour above it and below it. Answer: 264 of
# A's 417 skin px and 288 of B's 544. So for the whole stretch readers were asked about, most of every
# hand was drawn IN FRONT OF the object's surface rather than around its edge, and both `across_span` in
# the report and the docs' "the hand straddles the contour" describe arithmetic, not pixels. Every reader
# who said "laid on the edge" was describing the picture correctly.
#
# The exact span, so nobody quotes it wider than the pixels: run over all sixteen revisions,
# `hand_support.py` gives A an on-face count at every revision r0-r13 (33 to 264 px) and B a zero in
# r0-r3, picking the signature up from r4. The defensible claim is "every hand a cold reader was asked
# about, r6-r13", not "every hand in every revision".
#
# (One correction, because this comment previously overstated it: some skin does hang past the load's
# bottom edge — A's columns x109-113 reach 35 px below it. The defect was never that no part of the hand
# was outside the object; it is that the majority of it was still inside.)
#
# The hook construction could not fix that by tuning, and the reason is geometry: a hand whose palm
# sits UP THE FACE (HEEL_CM = -5.40) and whose fingers reach onto the band is drawn between two load
# tones, whichever way it is stretched. Load colour above and below the skin is the signature of a
# hand in front of a surface, not around an edge.
#
# A carrier's hand under a slab is the opposite: the palm is BELOW the object's silhouette, against
# background, and only the finger tips come up onto it. Then the object visibly rests ON the hand —
# the weight relation is causal instead of implied — and the skin against background is what makes
# it read. R8's warning against fingertips over bare background was measured on a hand whose whole
# mass sat outside the object and detached from any arm; here the mass below the object is continuous
# with the wrist and the sleeve above it, which is what a supporting hand looks like.
#
# Frame, still the slab's own: `across` is centimetres from the DRAWN lower edge, positive = past it.
# The band's outer silhouette is `band` (4.23 cm). Fingertips stay INSIDE it (contact); the palm sits
# `PALM_BELOW` past it (support, against background).
PALM_BELOW = 3.1        # cm of palm past the band's outer silhouette: 8 px of skin under the load
FINGER_ON = 1.2         # cm past the drawn edge that the fingertips rest at: on the band, not past it


def hand_under(cel, tag, u, base, mirror=+1.0, tone=SKIN, knuckle=None):
    """One carrier's hand SUPPORTING the slab from beneath, fingers curling up onto its band.

    Every number is in the slab's frame via `ACROSS`, so it cannot drift off the load; the arm is
    solved to the returned wrist exactly as before, and the depth contract (nearer than the load and
    nearer than its own sleeve) is unchanged — see GRIP_DEPTH.
    """
    band = W.SIDE_PX / W.SCALE
    sgn = -1.0 * mirror
    wide = 6.55                     # half the hand's width along the slab, as before: 34 px
    palm = band + PALM_BELOW        # the palm's centre: past the band's outer silhouette
    tip = FINGER_ON                 # the fingertips: on the band, still inside the load
    notch = band * 0.92             # between two fingers: the gap stops INSIDE the band
    wrist_p = WRIST_P

    def AA(pf, across_cm):
        return ACROSS(u, sgn * wide * pf, across_cm)

    # ONE closed silhouette: fingers along its upper edge (on the load), palm and heel along its lower
    # edge (against background, under the load). Three lobes, because 34 px / 3 = 11 px each is the
    # only count this scale carries; the notches come back to `notch`, so load colour shows between
    # two fingers and each lobe is an inked edge against the band.
    # The finger edge is drawn with SHARP corners and the palm with a smooth curve, because the two
    # need opposite treatment at this scale. Catmull-Rom over a 1.7 cm lobe rounds the notch away and
    # the hand silhouettes as one mound with a slit in it (measured on v7 at 8x); a square notch of
    # 1.7 cm across 1.5 px of ink reads as a finger joint. The palm keeps the smoothing, since it has
    # no corners to lose.
    palm_side = smooth([AA(wrist_p, palm + 1.5), AA(-1.02, palm + 2.1), AA(-1.05, tip + 2.4)], 3)
    fingers = [AA(-1.05, tip + 2.4)]
    for p0, p1 in ((-1.05, -0.62), (-0.55, -0.10), (-0.02, 0.44)):
        fingers += [AA(p0, tip + 0.35), AA(p0 + 0.05, tip), AA(p1 - 0.05, tip),
                    AA(p1, tip + 0.35), AA(p1, notch)]
    back = smooth([AA(0.44, notch), AA(wrist_p, tip + 1.8), AA(wrist_p * 0.94, palm + 1.9)], 2)
    _poly(cel, f"{tag}-hand", palm_side + fingers + back, base + 0.40, tone,
          shade=shade(tone, 0.86), ink=ink(tone))

    # the knuckle band, on the fingers where they bend over the band: the mark that says the hand is
    # closed on something, drawn as ONE value step and no ink (this file records why thin ink fails).
    _poly(cel, f"{tag}-knuckle-band",
          [AA(-1.00, tip + 1.35), AA(0.40, tip + 1.15), AA(0.38, tip + 2.30), AA(-0.98, tip + 2.5)],
          base + 0.42, shade(tone, 0.70), ink=None)

    # the thumb: on the NEAR face of the load, rising from the palm's outer side, so the hand is
    # continuous with the surface it holds and the force has a visible direction (up, into the load).
    th = [AA(0.44, tip + 2.0), AA(0.92, tip + 3.4), AA(0.66, tip + 4.6), AA(0.30, tip + 3.0)]
    _poly(cel, f"{tag}-thumb", smooth(th, 2), base + 0.46, shade(tone, 1.06), ink=ink(tone))

    # the contact shadow: a thin dark line where the load's band meets the fingers, INSIDE the band.
    # Unlike the old under-finger wedge this one has surface to land on — the fingers stop at `tip`,
    # 0.9 cm inside the band's outer silhouette, so 0.9 cm of band is above them.
    sh = [AA(-0.98, tip - 0.10), AA(0.42, tip - 0.10), AA(0.42, tip + 0.55), AA(-0.98, tip + 0.55)]
    _poly(cel, f"{tag}-grip-shadow", sh, base + 0.10, shade(P.MATTRESS_EDGE, 0.58), ink=None)

    wrist = AA(wrist_p * 0.92, palm + 1.9)
    return dict(wrist=wrist, wrist_px=W.paper(*wrist), base=base,
                across_span=(tip, palm + 1.9))


def hand(cel, tag, u, base, mirror=+1.0, tone=SKIN, knuckle=None):
    """Dispatch: the r27 supporting hand. The r0-r13 hook construction is kept below, unused, because
    its failure is the reason this file changed — see `hand_hook`."""
    return hand_under(cel, tag, u, base, mirror=mirror, tone=tone, knuckle=knuckle)


def hand_hook(cel, tag, u, base, mirror=+1.0, tone=SKIN, knuckle=None):
    """The r0-r13 hook. NOT drawn any more. Measured on r13: 63% of A's skin and 53% of B's had load
    colour above AND below it, i.e. the hook drew a hand in front of a surface (see `hand_under`). Kept
    whole so the next reader can see what the hook revisions were actually building."""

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
    across_hang = band + HOOK_DROP      # the fingers' lower edge: past the band's own silhouette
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
    # R21 (r10): the scallop is GONE from the silhouette, and this is the change the fragment
    # study paid for. Through r9 the outline carried three lobes whose notches came back to
    # `across_tip - 1.45`, so what survived as the hand was a thin scalloped RIBBON skimming the
    # band. The depth engine says exactly that: on the shipped r9 the visible `a-hand` is 264 px^2
    # and `a-knuckle-band` is 2.9 px^2 -- the band that was supposed to say "wrapped" is not
    # drawn at all.
    #
    # The fragment measured the alternative against two blind readers and it is the opposite
    # construction: ONE smooth closed mitt (what a hand holding something really silhouettes as),
    # with the fingers as separate FILL-ONLY capsules on top. The reason is geometric, not
    # stylistic -- a smooth silhouette occludes the side band under its whole width (the fragment's
    # hand covered 35 of 37 band columns), while a notched one lets band colour up between the
    # lobes and reads as fingers that are not there. A notch is 1-2 px at 2.6 px/cm and vanishes
    # into the outline; a capsule has its own outline, so the dark line between two fingers is drawn.
    # R21b: WHERE the widest part of the hand sits, which the first cut of this got wrong.
    # An ellipse centred on the midpoint of (-5.4 face, +4.3 band) puts its knuckles at -0.54 cm,
    # i.e. 0.54 cm UP THE FACE, so its bulk never crosses the edge and the side band runs on
    # unbroken below it. Measured on that build: the band was fully hidden in only 10 of 28 columns
    # at B (the fragment's mitt, whose knuckles sit 0.8 cm PAST the contour, hides 35 of 37).
    #
    # So the shape is an egg, not an ellipse: the knuckle station is placed mid-band and the profile
    # is asymmetric about it, reaching 7.4 cm up the face (the palm) and only 2.3 cm past the edge
    # (the fingers). That asymmetry is also what a hand hooked over an edge looks like from behind:
    # the knuckles stand proud of the edge, the palm recedes away up the surface it grips.
    # The 2.3 cm outer reach is NOT a taste number: 4.3 cm is the band's own outer silhouette
    # (`SIDE_PX`), and r8 measured that pushing tips past it cost 33 px (A) / 58 px (B) of skin
    # drawn over bare background -- the "lobe hanging free in the air" both r7 readers named. The
    # knuckles can cross the contour; the fingers cannot leave the load.
    #
    # R23 (r11): the silhouette is not an egg any more, and the reason is measured, not aesthetic.
    #
    # THE FINGERS WERE NEVER DRAWN. study/probe_part_area.py sums the shoelace area of every path
    # the depth engine keeps, per piece. On r10f it reports `a-finger2` 0.0 px^2 and `b-finger2`
    # 0.0 px^2, with finger0/1 absent from the visible list entirely, while the palms keep 324 and
    # 1095 px^2. Both palms were drawn at depth base+0.40 and their own fingers at base+0.36, so the
    # palm's fill was IN FRONT of the fingers it was supposed to be lying on and the engine erased
    # them exactly as instructed. Every "no finger separation" verdict from r6 to r10 -- a ladder, a
    # rake, a flat lump, a mitt -- is a reviewer describing a picture in which the fingers do not
    # exist. Ten revisions of silhouette tuning could not fix that, because it was never geometry.
    #
    # Bringing them in front is not the fix either: at 3.3 cm across a capsule is 8.6 px, and cel
    # grows a 1.5 px ink ring on every piece, so an inked capsule has no interior left (measured on
    # variant g5/g7: the palm's middle just lightened). A finger has to be in the OUTLINE, where the
    # notch between two lobes is loaded colour rather than ink, and where there is no second contour
    # to swallow.
    #
    # So: one closed hand-shaped outline, built as three FINGER LOBES crossing the contour, a
    # KNUCKLE line across the back, and a WRIST that narrows. The wrist is the part r10 never had:
    # the old egg was `wide` = 6.55 cm at the wrist point, so the hand met its sleeve at the hand's
    # own widest station, and a grip whose outline does not narrow toward the arm has no direction
    # of pull. Readers said "laid on" for that reason, and "a wrist" is what they asked for.
    #
    # Lobe geometry, from the band: the notch floor is knuckle_cm (inside the band, so the hand still
    # covers the contour the way a hooking hand must) and each lobe's tip reaches `across_tip`, which
    # r8 measured as the furthest skin that keeps load underneath it. That is the same pair of
    # numbers as before -- what changed is that both now live in the silhouette.
    # R24 (r12): the notch floor is now a PARAMETER, because the two grips measurably disagree.
    # The single value 1.10 was inherited from r21b, which argued the knuckles belong mid-band
    # (2.11 cm on a 4.23 cm band) and then shipped a number near the edge -- 1.10 is 26% of the
    # band, so the notches between the lobes had almost no band colour to let through and the hand
    # silhouetted as one continuous mound. Measured on identical builds differing only in this
    # number: at B, 2.10 cm makes the pale notch between the lobes visible and narrows the hand
    # toward the wrist, with the band-below-hand criterion unchanged at B (14 of 26 hand columns,
    # 53%, per `probes/band_below.py` -- the old 14/25 came from a throw-away counter); at A the
    # same value thins the mitt into a pointed blob. So B takes the mid-band value its own geometry
    # asks for and A keeps the one that reads as a hand. `knuckle=None` keeps both call sites
    # explicit rather than defaulting silently to one carrier's number.
    knuckle_cm = 1.10 if knuckle is None else knuckle   # the notch floor, between the lobes
    # R25 (r13): 0.45 -> WRIST_P, and this is the measurement behind the change.
    # `wide` is documented above as HALF the hand's width along the slab: 6.55 cm, 13.1 cm, 34 px.
    # The outline only ever spanned pf -1.00..+0.45 = 1.45 of the 2.0 half-widths, i.e. 9.5 cm =
    # 24.7 px -- 27 % narrower than the file's own spec, and below the ceiling this file records
    # twice ("four lobes... renders as a rake", "hands below ~30 px read as a ladder"). Three
    # lobes across 24.7 px are 8 px each, which IS a rake; the lobes were never the problem.
    # Measured on the shipped r12 render, A's hand outline is x108-126 = 19 px wide on paper (the
    # part that survives occlusion), while the spec at `wide` would be 34.
    # So the palm now reaches the full station the spec names, and the wrist moves out with it. The
    # knuckle side is unchanged (-1.00): the fingers must not move, they are placed on the drawn edge.
    ha_in = knuckle_cm - across_heel                  # up the face to the heel
    wrist_p = WRIST_P                                 # where the sleeve ends, in `wide` units

    def AA(pf, across_cm):
        """A point on the hand's own outline: `pf` in units of `wide` ALONG the slab, `across_cm`
        from the drawn lower edge (negative = up the face). One helper so the outline below reads as
        a shape and not as trigonometry."""
        return GRIP(sgn * wide * pf, across_cm)

    outline = [
        # the face side, wrist -> far end: a WEDGE. Narrow at the wrist, wide at the knuckles.
        AA(wrist_p, across_heel + 1.15),
        AA(0.05, across_heel - 0.15),
        AA(-0.72, across_heel + 0.30),
        AA(-1.00, knuckle_cm - 0.35),
    ]
    # three lobes over the edge, each dipping back to the notch floor between them
    # R26: the lobes now hang PAST the load's lower silhouette (`across_hang`), not merely onto the
    # band. The notch floor stays `knuckle_cm` (inside the band), so each lobe is a finger that leaves
    # load colour above it, crosses the silhouette, and shows below it — the only construction in which
    # a hand can occlude an edge. R8's warning ("the fingers cannot leave the load": 33/58 px of skin
    # over bare background) was measured on a hand whose WHOLE mass sat past the band; here the mitt is
    # still anchored on the face and band and only the finger tips clear it, by 2.6 cm.
    for p0, p1 in ((-0.97, -0.62), (-0.50, -0.14), (-0.04, 0.33)):
        outline.append(AA((p0 + p1) / 2.0, across_hang))
        outline.append(AA(p1, knuckle_cm + 0.35))
    outline.append(AA(wrist_p * 0.96, across_hang * 0.72))
    _poly(cel, f"{tag}-hand", smooth(outline, 3), base + 0.40, tone,
          shade=shade(tone, 0.86), ink=ink(tone))
    # (the three fill-only capsules are gone: measured 0.0 px^2 visible, and their ink swallowed the
    # little interior they had. The lobes above are the same three fingers, in the outline.)

    # 2. the knuckle band: one value step across the hand at the contour, where the fingers bend
    #    over the edge. Two short grooves were tried first and rendered as two crossing scratches —
    #    at 2.6 px/cm an 0.55 cm stroke is 1.4 px wide, so a groove is a line, and two lines inside
    #    a 34 px mitt read as damage to the hand, not as fingers. One band states the same fact
    #    (this is where the hand folds) without drawing anything thinner than it can carry.
    _poly(cel, f"{tag}-knuckle-band",
          [AA(-0.92, knuckle_cm + 0.55), AA(0.30, knuckle_cm + 0.40),
           AA(0.26, knuckle_cm - 0.10), AA(-0.90, knuckle_cm + 0.05)],
          base + 0.42, shade(tone, 0.70), ink=None)

    # 3. the knuckle line: one darker band across the hand at the contour, where the fingers bend.
    #    This is the mark that says the hand is wrapped, and it is on the load's edge, so it also
    #    states where the edge is.
    k = [AA(-0.92, knuckle_cm + 0.10), AA(0.30, -0.05),
         AA(0.28, -0.60), AA(-0.90, -0.48)]
    _poly(cel, f"{tag}-knuckles", k, base + 0.44, shade(tone, 0.72), ink=None)

    # 4. the shadow the hand throws on the side band, under the fingers: one soft wedge that follows
    # 4. the shadow the hand throws on the side band, under the fingers: one soft band that follows
    #    the fingertips. It is what makes the hand sit ON the load rather than in front of it.
    #
    #    R24 (r12): WHERE THIS USED TO LAND was the defect, and it is arithmetic. `across_tip` is
    #    4.32 cm from the drawn edge and the band's outer silhouette is at 4.23 cm, so the old
    #    polygon -- `across_tip + 0.05` to `across_tip + 1.05` -- spanned 4.37..5.37 cm, i.e. 0.00 cm
    #    of it overlapped the band and 100% of it was drawn on bare background. The one cue whose
    #    whole job is "the hand rests ON this surface" landed entirely off the surface. It survived
    #    ten revisions because it is dark-on-dark outside the load and nobody measured it.
    #    It now sits INSIDE the band: from the fingertip line back to the drawn edge, which is the
    #    only region where a hand can cast onto load.
    sh = [GRIP(-wide * 1.02, across_tip + 0.05), GRIP(wide * 1.02, across_tip + 0.05),
          GRIP(wide * 1.10, across_tip + 1.05), GRIP(-wide * 1.10, across_tip + 1.05)]
    _poly(cel, f"{tag}-grip-shadow", sh, base + 0.10, shade(P.MATTRESS_EDGE, 0.58), ink=None)
    # R24 (r12): the shadow's POSITION was tried and reverted in the same round. It was found to
    # span 4.37..5.37 cm while the band's outer silhouette is at 4.23 cm, i.e. 0.00 cm of it fell on
    # the load at all. Moving it inside the band (4.17 cm back to 1.27 cm) was built as r12c and
    # MEASURED: columns with band colour visible below the hand at B fell 56% -> 36%. The shadow
    # eats exactly the band colour that proves the load continues past the hand, so it costs more
    # than it buys.
    #
    # The geometry says why, and it is the same fact that killed the TIP_BANDS experiment: the
    # fingertips reach 4.32 cm of the band's 4.23 cm, so there is NO surface outside the fingers and
    # inside the band for a contact shadow to occupy. Under the fingers the hand covers it. This cue
    # cannot work at this grip geometry, and the honest state is that the hand's contact is not
    # shown -- not that a parameter was wrong.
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
    # R23: the thumb's BODY moves inside the palm. Measured on r10f: `th` spanned
    # across_heel+0.15 .. across_heel-1.90 = -5.25 .. -7.30 cm from the edge, while the palm's own
    # face reach was across_heel = -5.40 cm, so ~90 % of the thumb lay OUTSIDE the palm's silhouette
    # with only its ink describing it -- the pale lobe that sits on top of the mitt in both 6x crops,
    # and the same "unnameable debris" defect this file records twice. It now starts inside the
    # palm's own fill and passes the heel by 1.05 cm, so the reader sees a thumb continuing the
    # hand, not an oval beside it.
    th = [AA(0.50, across_heel + 1.20), AA(0.94, across_heel - 0.35),
          AA(0.56, across_heel - 1.10), AA(0.16, across_heel + 0.40)]
    _poly(cel, f"{tag}-thumb", smooth(th, 2), base + 0.46, shade(tone, 1.06), ink=ink(tone))
    n = [AA(0.68, across_heel - 0.92), AA(0.88, across_heel - 0.50),
         AA(0.50, across_heel - 0.58)]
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
                across_span=(across_heel, across_hang))
