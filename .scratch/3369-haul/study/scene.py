#!/usr/bin/env python3
"""One grip, at the scene's own scale, with the weight cues added one at a time.

    .venv/bin/python .scratch/3369-haul/study/scene.py --out study/look

Why a fragment and not the frame: nine revisions of the whole picture moved the grip and the blind
readers still said "no hand holds this" and "nothing looks heavy". At 640x700 one change is buried
under everything else that moved with it. Here the sheet is 360x300 px at the SAME 2.6 px/cm, so a
hand is still 34 px across and every conclusion survives being moved back in.

WHAT THE GRIP IS, after two failed constructions in this file (recorded so they are not re-tried):

  * r5-r9 drew the hand the wrong way round: heel on the face, fingertips on the side band, palm
    down. Every blind reader described the result as "a palm resting on the top face". The carrier
    stands BELOW the slab, so the hand comes up around the NEAR edge and its fingers lie ON the
    visible face, pointing away from the reader. What a viewer sees is therefore the BACK of the
    hand plus a knuckle ridge at the contour — not fingertips.
  * Four lobes in the silhouette read as a rake, and three long ones read as a claw: 13 cm of hand
    over 4 fingers is 8 px per finger at this scale, which is the ceiling the doorway slice already
    recorded ("hands below ~30 px read as a ladder"). So the silhouette is a MITT, and the fingers
    are two shallow grooves inside it, drawn as fill with no ink.

Variants:
  v0  control, drawn the way r9 draws it: the hand rests on the face and stops at the contour
  v1  the mitt crosses the contour and folds over the near edge, three shallow finger grooves
  v2  + the soft load's contour dented where the hand presses
  v3  + a contact shadow: one copy of the mitt's own outline, offset away from the light
  v4  + the thumb on the face, and the ticking bending round the hand
  v5  + a taut forearm: a straight line of pull leaving the wrist, not a bent tube
  v6  the two defects v5's blind read named, and nothing else: the fingertips now pass the load's
      OUTER contour (they used to stop inside it, so the band's outline ran unbroken under the
      hand -- "no finger is drawn on the far side of any edge"), the contact shadow is dark and
      lands on the band where the hand actually blocks the light ("no contact shadow" was measured
      as true: the pale tint was a 6 % step nobody could see), and the dent deepens so the load
      gives where it is held ("no compression at the grip").
"""
import argparse
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "vendor"))
sys.dont_write_bytecode = True

from cut import Cel, smooth  # noqa: E402
from plane import AG, AXIS0, AXIS1, BAND_C, D, HALF, ORIGIN, PAPER_H, PAPER_W, SCALE, paper  # noqa: E402

FACE = "#d9d3c3"
EDGE = "#b4ae9e"
BAND = "#bdb294"
SLEEVE = "#47392f"
SLEEVE_SH = "#3f332a"
SKIN = "#9a6c52"
SKIN_SH = "#8a604a"
INK = "#4b3427"
BG = "#5d625c"

LEN = math.hypot(AXIS1[0] - AXIS0[0], AXIS1[1] - AXIS0[1])
ALONG = ((AXIS1[0] - AXIS0[0]) / LEN, (AXIS1[1] - AXIS0[1]) / LEN)
DOWN = (ALONG[1], -ALONG[0])   # down-paper: the side the carrier stands on

WIDE = 6.5                     # half the hand's width along the slab: 13 cm = 34 px
OVER_FACE = 7.0                # how far the fingers reach onto the visible face, cm
OVER_EDGE = 2.2                # how far the palm shows past the near edge, cm


def pt(a, d):
    """(cm along the axis from AXIS0, cm across it, + = down-paper) -> world point."""
    return (AXIS0[0] + ALONG[0] * a + DOWN[0] * d,
            AXIS0[1] + ALONG[1] * a + DOWN[1] * d)


def shifted(pts, dx_px, dy_px):
    """The same polygon moved in PAPER pixels, back in world cm.

    A shadow built this way cannot detach: it is a copy of the outline that casts it, so the two
    always overlap. The first version put a separate quad under each finger and drew three pale
    marks floating on the face — debris, at any zoom.
    """
    out = []
    for p in pts:
        px, py = paper(*p)
        out.append(((px + dx_px - ORIGIN[0]) / SCALE, (ORIGIN[1] - (py + dy_px)) / SCALE))
    return out


def half_at(a, dent=0.0):
    """The drawn half-width at station a. `dent` squeezes the silhouette at the grip, and the hand
    is placed from THIS function, so silhouette and grip cannot disagree (the r6/r7 defect: every
    hand sat 3-4 cm on the face side of the edge it was meant to hook over)."""
    if dent <= 0.0:
        return HALF
    return HALF - dent * math.exp(-((a - AG) / 9.0) ** 2)


# ------------------------------------------------------------------------------------------------
def droop(a, cant):
    """Down-paper offset of the slab's centre line at a, for a load held at the grip.

    Why this cue and not another. Two weight cues were built into this fragment and both were
    MEASURED INVISIBLE, not mistuned:

      * the contact shadow (v3-v8) is a copy of the hand's own outline, and every offset that
        clears the palm's silhouette lands the copy under the carrier's own forearm. Measured on
        v7 and v8: 0 exact-tone shadow pixels in the render, and the v8 ASCII map shows the offset
        tone in the sleeve's rows, not on the band. A shadow cannot be thrown where the thing that
        casts it is standing.
      * the dent in the contour (v2-v8) is placed at the grip station, which is exactly where the
        hand covers the contour. s3 measured it from the outside: "the near contour stays within
        2.5 px of a straight fit across 104 sampled columns". The dent is real geometry and it is
        under the hand.

    Both failures share a cause: they put the weight cue where the hand already is. A load held
    at one point has a FREE END, and torque about the grip shows on that end and nowhere else.
    Real slab, far end overhanging the hand: it bends down there, and the droop grows
    quadratically with distance from the grip, which is what a cantilever does. Nothing occludes
    it, so it is the one cue a reader can count.
    """
    if cant <= 0.0 or a <= AG:
        return 0.0
    t = (a - AG) / (LEN - AG)
    return cant * t * t


def slab(cel, dent=0.0, cant=0.0):
    n = 26
    near, far, outer = [], [], []
    for i in range(n + 1):
        a = LEN * i / n
        p = pt(a, droop(a, cant))
        h = half_at(a, dent)
        near.append((p[0] + DOWN[0] * h, p[1] + DOWN[1] * h))
        far.append((p[0] - DOWN[0] * h, p[1] - DOWN[1] * h))
        o = h + BAND_C
        outer.append((p[0] + DOWN[0] * o, p[1] + DOWN[1] * o))
    # the thickness face protrudes past the face's own contour; drawn first so the face covers its
    # upper part and only a strip shows
    cel.piece("band", smooth(outer + near[::-1], 3), D["band"], EDGE)
    cel.piece("face", smooth(near + far[::-1], 3), D["face"], FACE)
    s0, s1 = pt(9.0, -8.0), pt(LEN - 9.0, -10.4 + droop(LEN - 9.0, cant))
    cel.piece("stripe", [(s0[0], s0[1] + 0.9), (s1[0], s1[1] + 0.9),
                         (s1[0], s1[1] - 0.9), (s0[0], s0[1] - 0.9)], D["stripe"], BAND)


# ------------------------------------------------------------------------------------------------
def chain(cel, wrist_a, wrist_d, taut):
    """Forearm from the wrist, leaving the sheet away from the load.

    `taut` is a straight line of pull with no bend: under load the arm is a tension member, not a
    bent tube. This crop has no shoulder in it, so the sleeve simply leaves the frame.
    """
    wrist = pt(wrist_a, wrist_d)
    if taut:
        far = pt(wrist_a + 26.0, wrist_d + 74.0)
        widths = (4.6, 5.8)
    else:
        far = pt(wrist_a - 2.0, wrist_d + 62.0)
        widths = (4.2, 6.8)
    tx, ty = far[0] - wrist[0], far[1] - wrist[1]
    ln = math.hypot(tx, ty) or 1.0
    nx, ny = -ty / ln, tx / ln
    left = [(p[0] + nx * w, p[1] + ny * w) for p, w in ((wrist, widths[0]), (far, widths[1]))]
    right = [(p[0] - nx * w, p[1] - ny * w) for p, w in ((wrist, widths[0]), (far, widths[1]))]
    cel.piece("sleeve", smooth(left + right[::-1], 3), D["sleeve"], SLEEVE,
              shade=SLEEVE_SH, ink="#1e1814")


# ------------------------------------------------------------------------------------------------
def capsule(a, d, half_a, half_d, n=14):
    """A rounded capsule in the slab's frame: centre (a, d), half-extents in cm.

    Fingers are capsules rather than lobes cut into the palm's silhouette. A notch in a silhouette
    is 1-2 px at this scale and disappears under the outline; a capsule has its OWN outline, so the
    dark line between two fingers is drawn, and it is the line that makes them countable.
    """
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        out.append(pt(a + half_a * math.cos(t), d + half_d * math.sin(t)))
    return out


def palm_outline(edge, over_face, over_edge):
    """The back of the hand: a rounded mass that straddles the near contour.

    Its spine runs across the slab; its half-width is widest at the knuckles and pinches at the
    wrist end, so the shape is a hand and not a lozenge.
    """
    n = 10
    top = edge - over_face
    bot = edge + over_edge
    mid = (top + bot) * 0.5
    half = (bot - top) * 0.5
    spine, widths = [], []
    for i in range(n + 1):
        s = i / n
        spine.append(pt(AG - WIDE + 2 * WIDE * s, mid))
        widths.append(half * (0.78 + 0.22 * math.sin(math.pi * s)))
    left, right = [], []
    for i, p in enumerate(spine):
        a = spine[max(i - 1, 0)]
        b = spine[min(i + 1, len(spine) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(tx, ty) or 1.0
        nx, ny = -ty / ln, tx / ln
        left.append((p[0] + nx * widths[i], p[1] + ny * widths[i]))
        right.append((p[0] - nx * widths[i], p[1] - ny * widths[i]))
    return left + right[::-1]


def hand(cel, wrap, dent, contact, thumb, taut, over_edge=None, shadow_dark=False,
         fold=True, shadow_off=None):
    """`over_edge` overrides how far the palm shows past the near contour, in cm.

    v5's blind read settled what was wrong with the default, in its own words: "no finger is drawn
    on the far side of any edge", "the band runs continuously under the fingers". Measured, that is
    arithmetic: the hand was placed at OVER_EDGE = 2.2 cm while the side band is BAND_C = 4.2 cm
    thick, so no part of it ever reached the load's OUTER silhouette. The band's own outline ran
    unbroken beneath the hand and the hand sat in front of the face instead of around the edge.
    A hand on a 30 cm slab passes about half of itself past the outer contour, drawn against
    whatever is behind the load; that is the one cue this style cannot fake by laying a palm flat.
    """
    edge = half_at(AG, dent)
    over = OVER_EDGE if over_edge is None else over_edge
    if not wrap:
        # control: the palm mass entirely on the face, its lowest point ON the contour, no fingers
        # across it — the r9 construction, kept so the comparison has a floor
        outline = palm_outline(edge - over, OVER_FACE, 0.0)
        cel.piece("hand", smooth(outline, 3), D["hand"], SKIN, shade=SKIN_SH, ink=INK)
        chain(cel, AG + WIDE * 0.4, edge - over + 0.4, False)
        return

    # 1. the fingers FIRST, on the visible face, three capsules reaching up the pale face away
    #    from the reader. Each has its own outline, so the dark line between two fingers is drawn
    #    and the fingers are countable at 1:1. They are 3.3 cm wide = 8.6 px, which is the floor
    #    for a finger at this scale; narrower and they comb.
    fingers = []
    for i, a0 in enumerate((-0.62, 0.0, 0.62)):
        c = capsule(AG + WIDE * a0, edge - OVER_FACE * 0.52, 1.7, OVER_FACE * 0.50)
        fingers.append(c)
        cel.piece(f"finger{i}", c, D["finger"] + 0.03 * i, SKIN, shade=SKIN_SH, ink=INK)

    # 2. the back of the hand: one rounded mass straddling the contour, drawn OVER the fingers'
    #    lower ends so the hand is continuous with them. Its lower edge crosses the thickness face,
    #    which is the fact r5-r9 never drew: the palm is on the reader's side of the load.
    outline = palm_outline(edge, OVER_FACE * 0.62, over)
    cel.piece("hand", smooth(outline, 3), D["hand"], SKIN, shade=SKIN_SH, ink=INK)

    # 3. the knuckle ridge where the hand folds over the contour: a value step, not a line. At
    #    2.6 px/cm a 0.5 cm line is 1.3 px and reads as damage to the hand.
    k = [pt(AG - WIDE * 0.86, edge - 1.2), pt(AG + WIDE * 0.86, edge - 1.0),
         pt(AG + WIDE * 0.84, edge + 1.2), pt(AG - WIDE * 0.84, edge + 1.4)]
    cel.piece("knuckles", k, D["knuckles"], "#a2765a", ink=None)

    # 4. the shadow the hand throws: copies of the SAME outlines, moved away from the light. A
    #    shadow that is a copy cannot detach from what casts it; the first version put one separate
    #    quad under each finger and drew three pale marks floating on the face.
    #    v6: the pale tint ("#c2b79d", a 6 % step on the face) was invisible — the reader counted
    #    "no contact shadow" against the picture. The dark variant is offset a shorter distance so
    #    it lands on the band past the contour, where the hand actually blocks the light.
    if contact:
        # MEASURED on v6/v7: at (1.8, 2.4) the shadow is a copy of the hand offset 2 px, and the
        # hand is drawn on top of it, so 0 px of the shadow tone survive in the render (exact match
        # 0; 10 px within a distance of 12, all anti-aliasing on the hand's own rim). The cue the
        # docstring claimed was present did not exist. v8 pushes it down the paper instead of
        # sideways: the light comes from above the face (the band is the dark face), so the hand
        # throws its shadow DOWN onto the band, where 4-5 px of it can clear the palm's silhouette.
        tone = "#7f7566" if shadow_dark else "#c2b79d"
        off = shadow_off if shadow_off is not None else ((1.8, 2.4) if shadow_dark else (2.6, 3.4))
        cel.piece("contact", shifted(smooth(outline, 3), *off), D["contact"], tone, ink=None)
        for i, c in enumerate(fingers):
            cel.piece(f"contact-f{i}", shifted(c, *off), D["contact"], tone, ink=None)

    # 5. the thumb: on the face, on the carrier's body side, laid along the slab and pressing in.
    #    It is the part of a grip an open hand cannot have, and it is what makes the palm's far side
    #    and the fingers' near side visibly opposite faces of the same edge.
    if thumb:
        t = capsule(AG + WIDE * 0.94, edge - OVER_FACE * 0.42, 3.2, 1.5)
        cel.piece("thumb", t, D["thumb"], "#a8795c", ink=INK)
        n = capsule(AG + WIDE * 0.80, edge - OVER_FACE * 0.46, 1.1, 0.8, n=10)
        cel.piece("nail", n, D["nail"], "#c99a78", ink=None)
        # the ticking bends where the hand presses it: a crease on the face, load-coloured, tucked
        # against the palm's own edge so it cannot read as a separate tick.
        # v7 removes it: it is placed from the half-width AT THE GRIP but sits 8.7 cm up the slab,
        # where the dent has already relaxed, so its lower corner poked past the local contour and
        # showed as a pale leaf lying loose on the edge (the "debris" doubt on v6, confirmed at
        # 10x). A cue that needs its own collision check is not worth 4 px of crease.
        if fold:
            f = [pt(AG - WIDE * 1.34, edge - OVER_FACE * 0.34), pt(AG - WIDE * 0.96, edge - OVER_FACE * 0.30),
                 pt(AG - WIDE * 0.98, edge + 0.1), pt(AG - WIDE * 1.38, edge + 0.1)]
            cel.piece("fold", f, D["fold"], "#c9c0a8", ink=None)

    chain(cel, AG + WIDE * 0.30, edge + over - 1.0, taut)


# ------------------------------------------------------------------------------------------------
VARIANTS = {
    "v0": dict(wrap=False, dent=0.0, contact=False, thumb=False, taut=False),
    "v1": dict(wrap=True, dent=0.0, contact=False, thumb=False, taut=False),
    "v2": dict(wrap=True, dent=1.4, contact=False, thumb=False, taut=False),
    "v3": dict(wrap=True, dent=1.4, contact=True, thumb=False, taut=False),
    "v4": dict(wrap=True, dent=1.4, contact=True, thumb=True, taut=False),
    "v5": dict(wrap=True, dent=1.4, contact=True, thumb=True, taut=True),
    # v6: the two cues v5's blind read named, plus the one it said was absent ("no compression at
    # the grip"). 7.0 cm past the near contour against a 4.2 cm band leaves ~7 px of finger showing
    # beyond the load's outer silhouette; the dent deepens 1.4 -> 2.6 cm. Nothing else moves, so a
    # difference between v5 and v6 is attributable.
    "v6": dict(wrap=True, dent=2.6, contact=True, thumb=True, taut=True,
               over_edge=7.0, shadow_dark=True),
    # v7: v6 minus the pale fold leaf that poked past the dented contour. One subtraction, so any
    # difference between v6 and v7 is attributable to that leaf alone.
    "v7": dict(wrap=True, dent=2.6, contact=True, thumb=True, taut=True,
               over_edge=7.0, shadow_dark=True, fold=False),
    # v8: v7 with the contact shadow moved to where it can be seen. One number.
    "v8": dict(wrap=True, dent=2.6, contact=True, thumb=True, taut=True,
               over_edge=7.0, shadow_dark=True, fold=False, shadow_off=(1.2, 4.6)),
    # v9: v7 plus the one weight cue the hand does not occlude -- the load's free end drooping
    # past the grip. v8's moved shadow measured 0 exact-tone px in the render (it lands under the
    # carrier's own sleeve), so v9 drops it instead of leaving a claim in the code.
    "v9": dict(wrap=True, dent=2.6, contact=False, thumb=True, taut=True,
               over_edge=7.0, fold=False, cant=9.0),
}


def build(flags):
    cel = Cel()
    slab(cel, dent=flags["dent"], cant=flags.get("cant", 0.0))
    hand(cel, **{k: v for k, v in flags.items() if k != "cant"})
    return cel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE / "look"))
    ap.add_argument("--only", default=None)
    args = ap.parse_args()
    # a RELATIVE --out resolves against the script, not the caller's cwd. Learned the hard way:
    # run from the worktree root, `--out study/look` silently wrote to .tmp/wt-haul/study/look,
    # outside the slice, and the build printed success. This is the wrong-tree defect DOCS-CHECK
    # found in the r9 probes; a path the author cannot predict is a path the reader cannot check.
    out = Path(args.out)
    if not out.is_absolute():
        out = HERE / out
    out.mkdir(parents=True, exist_ok=True)
    from limb import raster
    for name in ([args.only] if args.only else list(VARIANTS)):
        cel = build(VARIANTS[name])
        svg, seen = cel.svg(BG)
        (out / f"{name}.svg").write_text(svg, encoding="utf8")
        png = out / f"{name}.png"
        raster(svg, png, PAPER_W, PAPER_H)
        print(f"{name}: {len(cel.faces)} faces, {seen} visible paths, {png.stat().st_size} B")


if __name__ == "__main__":
    main()
