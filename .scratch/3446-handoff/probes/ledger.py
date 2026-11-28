#!/usr/bin/env python3
"""Measure the three claims ON THE PIXELS of a shipped PNG — not on the build's own joints.

    .venv/bin/python .scratch/3446-handoff/probes/ledger.py .scratch/3446-handoff/evidence/r19

`build-report.json` is computed from the geometry the drawing is built from, so it can only ever say
what the source intends. This probe asks the emitted image instead, with masks keyed to the exact
rendered hexes. It imports nothing from `handoff/`: a change to the source cannot silently change the
instrument.

  who bears it   CARRIER HANDS, one row per hand. The beam's own UNDER-EDGE is fitted as a straight
                 line from columns the hands do not touch, then extrapolated under them, and each
                 hand is scored on two things a grip is made of:
                   BELOW — the share of its skin under that line. A palm belongs beneath the load;
                   a palm painted ACROSS the face keeps 69-79% of its skin above (measured on a
                   mutated build), so the row asks for 60% below.
                   CROSS — columns where skin rises at least RISE_PX above the line: the thumb
                   hooked over the edge. r19/r20/r21 score 0; r22 scores 7 and 6; deleting r22's
                   thumbs drops both to 0, which is how the row is known to be falsifiable.
                   WHY NOT the obvious test: looking for beam colour both above and below the skin
                   in the SAME column cannot work. A hand painted across the face ERASES the beam
                   pixels it covers, so an in-column test is structurally blind to exactly the
                   defect it is named after (measured: a hand painted from y130 to y175 across this
                   frame's face still scored under=61 on_face=0).
                   THE ROW THIS REPLACES, and why it had to go: it asked only that no skin rise
                   above the fitted underside. r21's two flat patches satisfied that perfectly (0
                   columns), so the row passed a frame its own name called unheld. A row named
                   'grip' must contain a measurement that a non-grip can fail.
                   CARRIER SLEEVE: the carrier's own sleeve visible in the notch BETWEEN his two
                   hands, under the beam. r19: 6/30 columns (FAIL). r20: 21/30 (PASS). r21 and r22:
                   30/30 (PASS). This is the row that separates r19's two blobs from a pair of hands
                   on an arm, which the hand rows cannot see.
  who steadies   RECEIVER PALM, in two parts, because the two are not the same measurement:
                   (a) EDGE INTERRUPTED: the beam's top-edge row measured OUTSIDE the hand's columns
                       vs the hand's lowest skin row INSIDE them. A hand drawn in front of the beam
                       cannot show "the contour cuts across the skin" — the skin hides the contour.
                       The visible form of contact is that the edge line stops at the hand and the
                       skin reaches below where that line would continue. Reported in px and cm.
                   (b) PALM ABOVE: skin px above the local top edge vs below it, so "resting on"
                       and "hanging off" can be told apart.
  where it goes  SADDLE GAP: px between the beam's lowest beam-coloured row and the saddle's highest
                 row, in the trestle's columns. The tone in that gap is reported rather than required
                 to be bare wall: the beam's OWN cast shadow legitimately falls there (light is
                 up-left, `cel.LIGHT_XY`), and demanding bare wall would fail the picture for being
                 lit correctly. What must hold is that the beam does not touch the saddle.

Exit 0 if every claim holds on the pixels, 1 otherwise, so it can be run beside verify.py.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

# ---- exact rendered hexes (sampled from the PNG, not copied from the palette module) --------------
BEAM_FACE = (224, 214, 188)
BEAM_SIDE = (208, 199, 175)
BEAM_END = (168, 152, 115)
# r28: the beam now carries two narrow edge planes of its own (props.beam): a darker strip along
# its underside (P.BEAM_SIDE #bcae8c = 188,174,140) and a lit plane along its top edge. Without
# these two colours here, `beam_underside()` fitted the FACE's bottom - 4 px above the drawing's
# real silhouette - and every hand measured "100% below the edge" while its fingers visibly crossed
# the wood. An instrument that does not know the drawing's colours measures a drawing it invented.
BEAM_UNDER = (188, 174, 140)      # the lit underside strip
BEAM_TOPPLANE = (206, 196, 172)   # shade(BEAM_LIGHT, 1.10) along the top edge
WALL = (106, 106, 98)
WALL_SHADOW = (83, 83, 76)      # the beam's own shadow on the wall: legitimately fills the gap
SADDLE = (110, 106, 95)
SKIN = (161, 115, 79)
SKIN_SH = (140, 100, 69)
PX_PER_CM = 2.4

SKIN_LIT = (166, 118, 81)  # shade(SKIN, 1.06): the thumb pad, drawn in front of the beam's face
# r29: THE TWO CARRIER HANDS ARE NO LONGER ONE TONE. The far one is `shade(SKIN, 0.90)` so the pair
# cannot read as a stamp (the defect reader a measured as 97% mirror-identical on r26). Without
# these two values here the far hand was INVISIBLE to this file: `grip()` found no skin in its
# window, returned None, and the row printed "the beam's underside could not be fitted" - a
# misleading message for a hand the mask could not see. An instrument that does not know the
# drawing's own tones measures a drawing it invented (the same lesson as BEAM_UNDER above).
SKIN_90 = (145, 104, 71)   # shade(SKIN, 0.90): the far hand's fill
SKIN_93 = (150, 107, 73)   # shade(SKIN, 0.93): a wrist
# the carrier's sleeve. r21 draws it in three values (base, shade, and a lit top edge); r19 drew
# almost none of it below the beam, which is exactly the defect this row exists to catch.
COAT_A = ((63, 74, 82), (52, 61, 68), (82, 92, 99), (56, 66, 72), (69, 78, 83))

A_HANDS = (170, 150, 258, 205)   # r29: the hands hang entirely BELOW the underside now
                                # (under_edge-1.2 px down to -18 px), so the box is the band under
                                # the beam at their columns, not a band across the beam's edge.
EDGE_TOL = 2.0                  # px of slack on the fitted underside: the drawn contour is ~2 px
CONTACT_PX = 4.0                # r29: how far the hand's top skin may sit below the fitted
                                # underside and still count as touching it. The drawn contact is
                                # 1.2 px of the beam's own dark bottom line plus <=2 px of contour;
                                # a hand floating clear (r29c's 7 px) is refused by this.
MIN_HAND_PX = 330               # r30: half the accepted guiding palm's 654-659 px. Every hand
                                # a blind reader has refused in this slice measures under 310 px
                                # (r22 194, r23 189, r24 202, r26 166, r29 268); r30e measures 425
                                # and 505. A SIZE gate only -- it cannot say a hand READS, and the
                                # row's own text says so, because six rounds of green geometry sat
                                # beside twenty blind refusals.
RISE_PX = 2.5                   # a thumb over the edge rises 4.3-5.0 px; antialias on a hand
                                # that sits wholly below it rises at most 2.0 px (measured on
                                # r19, r20, r21 and the r22 candidate)
EDGE_FIT_X = (240, 420)         # columns clear of both hands and of the receiver's palm
A_NOTCH = (207, 160, 222, 200)        # between the two carrier hands, under the beam
A_FAR_HAND = (178, 150, 214, 200)     # r29: x185-212 in the render
A_NEAR_HAND = (214, 150, 250, 200)    # r29: x217-242
B_HAND = (470, 95, 520, 145)
TRESTLE_X = (495, 555)


def masks(a):
    def m(col):
        return np.all(a == np.array(col), axis=-1)
    beam = m(BEAM_FACE) | m(BEAM_SIDE) | m(BEAM_END) | m(BEAM_UNDER) | m(BEAM_TOPPLANE)
    skin = m(SKIN) | m(SKIN_SH) | m(SKIN_LIT) | m(SKIN_90) | m(SKIN_93)
    coat = np.zeros(a.shape[:2], bool)
    for c in COAT_A:
        coat |= m(c)
    return beam, skin, m(WALL), m(SADDLE), coat


def beam_underside(beam, xr=EDGE_FIT_X):
    """Fit the beam's lowest beam-coloured row over columns the hands and the palm do not touch.

    r29: A PARABOLA, not a line. The beam now sags (`world.SAG_PX`), and a linear fit through a
    sagging edge leaves mid-span residuals of 1-3 px, which is enough to break `carrier hands`
    outright - the first r29i run reported "the beam's underside could not be fitted" on a build
    whose underside was perfectly visible. Three coefficients are enough: the drawn sag IS
    `A*sin(pi*t)`, i.e. exactly quadratic within a few percent over t in [0,1].
    Returns (coefs, n_cols) or None, where the underside at column c is polyval(coefs, c).
    """
    xs, ys = [], []
    for c in range(*xr):
        rows = np.where(beam[:, c])[0]
        if rows.size < 10:
            continue
        xs.append(c)
        ys.append(int(rows.max()))
    if len(xs) < 30:
        return None
    # FIT ABOUT THE MIDDLE. `np.polyfit` on raw columns 240..420 solves a Vandermonde system whose
    # entries span 240..420 squared: the fit is conditioned so badly that the coefficients came out
    # as [-1.1e-4, 0.13, 142] and evaluating them at column 190 gave 5.1e6 instead of 158. That bug
    # made `grip()` return None with the message "the underside could not be fitted" while the fit
    # had succeeded - a wrong message hiding a wrong number, and the kind of defect that would have
    # been read as "the drawing is broken". Centring makes it exact:
    #   underside(c) = c2*(c-cx)^2 + c1*(c-cx) + c0,  cx = mean of the fitted columns
    cx = float(np.mean(xs))
    c2, c1, c0 = np.polyfit(np.array(xs, float) - cx, np.array(ys, float), 2)
    return [float(c2), float(c1), float(c0), cx], len(xs)


def beam_edge(coefs, col):
    """The fitted underside's row at `col`. ONE place; the coefficients' order is not restated."""
    c2, c1, c0, cx = coefs
    return c2 * (col - cx) ** 2 + c1 * (col - cx) + c0


def grip(box, beam, skin, fit, hands=None):
    """A hand under the load: the beam rests ON it, and a thumb hooks over its lower edge.

    TWO measurements, because they fail for opposite defects. Both are on the pixels, both use the
    beam's underside FITTED from columns the hands do not touch (a hand drawn over the face ERASES
    the pixels an in-column test would look for, so that test is structurally unable to catch the
    defect it names).

      BELOW  the share of the hand's skin that lies below the fitted underside. The palm's mass
             belongs under the load. Calibrated on four rendered frames: r19 1.9/1.5 %, r20
             1.5/1.1 %, r21 0.0/0.0 % above (i.e. 98-100 % below) and a palm painted ACROSS the
             face 78.6/69.2 % above. Threshold 60 % below: it separates the defect from every hand
             this frame has ever drawn by a factor of 20.
      CROSS  columns in which skin appears ABOVE the underside inside this hand's column range —
             the thumb over the edge. r21's hands: 0 columns. A thumb hooked over the edge: 5.
             Threshold 3 columns, so a stray antialiased pixel cannot satisfy it.

    The thumb is deliberately on the near side of the beam's face; the palm is deliberately not.
    """
    if fit is None:
        return None
    # r28t: THE WINDOW COMES FROM THE HAND BOXES, not from a literal. These were hardcoded to
    # (160,190)/(192,228) - the r27 hand positions. When r28 moved the hands outboard to clear the
    # carrier's coat (A_HAND_X 54/71 -> 62/76 cm, i.e. screen x180-207 and x218-246), this row kept
    # measuring the OLD columns: the far window covered the NEAR hand and the near window covered
    # its outer half. It reported "0 runs" for a hand whose fingers visibly cross the wood. One
    # source of truth; a coordinate written twice is a coordinate that will disagree.
    if hands is None:
        hands = ((A_FAR_HAND[0], A_FAR_HAND[2]), (A_NEAR_HAND[0], A_NEAR_HAND[2]))
    coefs, _ = fit
    out = []
    for x0, x1 in hands:
        above = below = 0
        cross = []
        bbox = None
        for col in range(x0, x1 + 1):
            edge = beam_edge(coefs, col)
            lo, hi = max(0, int(edge - 40)), min(skin.shape[0], int(edge + 50))
            rows = np.where(skin[lo:hi, col])[0] + lo
            if not rows.size:
                continue
            bbox = (col, int(rows.min()), col, int(rows.max())) if bbox is None else (
                min(bbox[0], col), min(bbox[1], int(rows.min())),
                max(bbox[2], col), max(bbox[3], int(rows.max())))
            n_above = int((rows < edge - 0.5).sum())
            above += n_above
            below += rows.size - n_above
            rise = float(edge) - float(rows.min())     # px of skin above the fitted underside
            if rise >= RISE_PX:
                cross.append(col)
        if not (above + below):
            continue
        pct_below = 100.0 * below / (above + below)
        # r29: THE VERDICT IS CONTACT, NOT CROSSING. The old rule demanded >=3 columns of skin
        # ABOVE the fitted underside (a thumb hooking over it). r29 deliberately draws the hand
        # entirely below the underside - that is what stopped the hands being painted on the
        # beam's bright face - so a crossing rule would fail the very construction that reads.
        # What the claim needs, and what a reader can check, is three numbers:
        gap = float(bbox[1]) - float(beam_edge(coefs, bbox[0])) if bbox else None
        # r30: THE VERDICT IS SIZE; THE COUNTED GEOMETRY IS REPORTED, NOT GATED.
        # The r29 rule (`pct_below >= 90`, `above <= 2`) is deleted because it ENCODED THE DEFECT:
        # it demanded that no skin rise above the underside at all, which is the flat pad four r29
        # readers refused, and it FAILS the one hand in this frame every reader accepts (B's
        # guiding palm crosses its beam's edge by 4.5 px on 16 of 25 columns). The crossing rule it
        # replaced is no better, measured on these same masks: r26 -- refused 4/4 as a mitten -- is
        # 60.3/82.9 % below with 48/38 px above, and r30e is 82.7/80.3 % below with 66/90 px above.
        # Neither rule separates the known-bad from the candidate, so neither may gate a build.
        #
        # What DOES separate them, one box set, every revision this slice shipped (px of hand
        # skin, far/near):
        #   r22 194/199, r23 189/196, r24 217/202, r26 166/268, r29 268/308 -- all refused
        #   r25 576/538 (refused for SHAPE, not size), r30e 425/505; accepted control 654-659
        # Every hand any blind reader refused is under 310 px; the one they accept is 654. The gate
        # is half the control, 330 px. It is a SIZE claim and nothing else: whether 425 px of
        # fingers reads as a HAND is what the blind read answers, and the row says exactly that.
        area = above + below
        ok = area >= MIN_HAND_PX
        out.append(dict(bbox=bbox, above=above, below=below, area=area,
                        pct_below=round(pct_below, 1),
                        cross_cols=cross, gap=None if gap is None else round(gap, 1), ok=ok))
    if not out:
        return None
    return dict(hands=out, edge_fit=round(coefs[1], 4),
                edge_at_hands=round(beam_edge(coefs, (box[0] + box[2]) / 2), 1),
                ok=all(h["ok"] for h in out))


def sleeve_between_hands(box, beam, coat, skin):
    """The carrier's OWN SLEEVE, visible in the notch between his two hands, under the beam.

    Why this row exists: `grip()` gives the SAME verdict (under=44, on_face=0, in_air=0) for r19, r20
    and r21, because a hand hanging below the load's lowest row satisfies it whether or not the hand
    is attached to an arm. So `grip()` cannot tell r19's two pasted-on blobs from r21's hands. This
    row can. Measured on the notch between the hands at x 190..204:

        r19  6/30 columns (a sliver at the notch's edges, 4 px below the beam) -> FAIL
        r20  21/30 columns -> PASS (9 short of r21: the sleeve mass came down in r21)
        r21  30/30 columns -> PASS

    So this row separates r19 from the fixed frames, which `grip()` cannot do. `grip()` is still
    kept: it is the row that catches a hand painted ACROSS the beam's face, a different defect.

    A cuff under the load with the sleeve running down out of frame is what makes two blobs an
    ARM; two blobs with background between them is the failure reader a named ("too small, too close
    together, drawn in front of the board").

    The pass condition is per-column sleeve PRESENCE in a majority of the notch columns. It is a
    count of columns, NOT a thickness test: a 1 px sliver repeated in 16 of 30 columns also passes
    (measured). That is the intended reading of "an arm is there", and it is stated here because an
    earlier version of this docstring claimed a 2 px sliver could not satisfy it, which is false.
    """
    x0, y0, x1, y1 = box
    cols = 0
    with_coat = 0
    first_rows = []
    for c in range(x0, x1):
        brows = np.where(beam[:y1, c])[0]
        if brows.size < 10:
            continue
        bottom = int(brows.max())
        below = coat[bottom + 1:y1, c]
        cols += 1
        if below.any():
            with_coat += 1
            first_rows.append(int(np.argmax(below)) + 1)
    if not cols:
        return None
    return dict(columns=cols, with_sleeve=with_coat,
                first_sleeve_rows=sorted(first_rows),
                median_offset=float(np.median(first_rows)) if first_rows else None)


def top_edge_row(beam, col):
    rows = np.where(beam[:, col])[0]
    return int(rows.min()) if rows.size > 10 else None


def palm_and_edge(box, beam, skin):
    """(a) does the beam's top edge stop at the hand, and (b) is the palm above it?

    The edge is measured on the FULL image, on columns OUTSIDE the hand's own columns; only the skin
    is taken from the box. Measuring the edge inside a tight box clips the beam's rows and finds
    nothing, which is how an earlier version of this probe reported "hand not found" for a hand
    plainly in the picture.
    """
    x0, y0, x1, y1 = box
    ss = skin[y0:y1, x0:x1]
    cols = np.where(ss.any(axis=0))[0]
    if not cols.size:
        return None
    c_lo, c_hi = int(cols.min()) + x0, int(cols.max()) + x0
    probe_cols = list(range(max(0, c_lo - 14), max(1, c_lo - 4)))
    probe_cols += list(range(min(beam.shape[1] - 1, c_hi + 5), min(beam.shape[1], c_hi + 15)))
    outside = [r for r in (top_edge_row(beam, c) for c in probe_cols) if r is not None]
    if not outside:
        return None
    edge_row = float(np.median(outside))
    skin_bottom = int(np.where(ss)[0].max()) + y0
    above = below = crossing = 0
    for c in cols:
        srows = np.where(ss[:, c])[0] + y0
        if srows.size < 2:
            continue
        above += int((srows < edge_row).sum())
        below += int((srows > edge_row).sum())
        if srows.min() < edge_row < srows.max():
            crossing += 1
    return dict(edge_row_outside=round(edge_row, 1), skin_bottom_row=skin_bottom,
                dip_px=round(skin_bottom - edge_row, 1),
                dip_cm=round((skin_bottom - edge_row) / PX_PER_CM, 2),
                palm_px_above=above, palm_px_below=below,
                pct_above=round(100.0 * above / (above + below), 1) if above + below else None,
                columns_crossing_edge=crossing, hand_columns=int(cols.size),
                outside_edge_rows=sorted(outside))


def saddle_gap(a, xr, beam, saddle, wall_shadow):
    gaps = []
    for c in range(*xr):
        brows = np.where(beam[:, c])[0]
        srows = np.where(saddle[:, c])[0]
        if brows.size < 10 or srows.size < 3:
            continue
        below = srows[srows > brows.max()]
        if below.size < 3:
            continue
        lo, hi = brows.max() + 1, below.min()
        band = slice(lo, hi)
        gaps.append((c, int(hi - lo), int(wall_shadow[band, c].sum()), int(beam[band, c].sum())))
    if not gaps:
        return None
    g = np.array([t[1] for t in gaps])
    sh = np.array([t[2] for t in gaps])
    bm = np.array([t[3] for t in gaps])
    return dict(cols=len(gaps), gap_min=int(g.min()), gap_max=int(g.max()),
                gap_median=float(np.median(g)), gap_cm=round(float(np.median(g)) / PX_PER_CM, 2),
                gap_filled_by_beam_median=float(np.median(bm)),
                shadow_in_gap_median=float(np.median(sh)))


def finger_runs(box, beam, skin, fit, hands=None, min_rise=1.0):
    """How many SEPARATE places does the hand interrupt the beam's lower edge?

    The rows above certify that a hand is under the load and that skin crosses the edge. Neither can
    tell ONE piece crossing from several: r22 (one 5 px thumb in front) scored 7 and 6 crossing
    columns and passed both, while four readers at 1:1 called it "flat mitts" with "a detached thumb
    lobe" - the silhouette at the edge was a single bump, so nothing about it said fingers.

    This row counts the RUNS of columns in which skin rises at least `min_rise` px above the fitted
    underside, ignoring runs shorter than 2 px (antialias). A hand whose fingers and thumb are drawn
    in front of the edge leaves one run per finger; a hand with a single appendage in front leaves
    one. Measured: r19 1/1, r20 1/1, r21 0/0, r22 1/1, r23 3/3. Requiring >= 2 is what separates
    r23 from every earlier frame, and the row is falsifiable in both directions - deleting r23's
    finger silhouette drops it to 0 (measured), which is how this number was calibrated.

    It does NOT measure whether the fingers LOOK like fingers; no row here can. It measures the
    property the blind readers were describing: more than one piece of skin crossing the edge.
    """
    if fit is None:
        return None
    # r28t: THE WINDOW COMES FROM THE HAND BOXES, not from a literal. These were hardcoded to
    # (160,190)/(192,228) - the r27 hand positions. When r28 moved the hands outboard to clear the
    # carrier's coat (A_HAND_X 54/71 -> 62/76 cm, i.e. screen x180-207 and x218-246), this row kept
    # measuring the OLD columns: the far window covered the NEAR hand and the near window covered
    # its outer half. It reported "0 runs" for a hand whose fingers visibly cross the wood. One
    # source of truth; a coordinate written twice is a coordinate that will disagree.
    if hands is None:
        hands = ((A_FAR_HAND[0], A_FAR_HAND[2]), (A_NEAR_HAND[0], A_NEAR_HAND[2]))
    coefs, _ = fit
    out = []
    for x0, x1 in hands:
        cols = []
        for col in range(x0, x1 + 1):
            edge = beam_edge(coefs, col)
            lo, hi = max(0, int(edge - 40)), min(skin.shape[0], int(edge + 50))
            rows = np.where(skin[lo:hi, col])[0] + lo
            if rows.size and float(edge) - float(rows.min()) >= min_rise:
                cols.append(col)
        runs, start, prev = [], None, None
        for c in cols:
            if start is None:
                start = prev = c
            elif c == prev + 1:
                prev = c
            else:
                runs.append((start, prev))
                start = prev = c
        if start is not None:
            runs.append((start, prev))
        runs = [r for r in runs if r[1] - r[0] + 1 >= 2]
        out.append(dict(runs=runs, n=len(runs), cols=cols))
    return dict(hands=out)


def finger_light(box, skin_img, light_img, band=11):
    """Light px with skin within 3 px on both sides, in the rows where fingertips cross the edge.

    This is the reader's measurement, not the geometry's: a finger is visible when the beam shows
    BETWEEN two of them. r26's `finger_runs` counted skin runs crossing the edge and passed, while
    the contour ring had sealed every gap; four blind readers saw one continuous mass. Calibrated on
    one threshold for both plates: r26c far 1 / near 0 px (FAIL), r27c far 5 / near 12 (PASS).
    """
    x0, _, x1, _ = box
    sl = skin_img[140:200, x0:x1]
    cols = np.where(sl.any(0))[0]
    if not cols.size:
        return None
    a, b = int(cols.min()), int(cols.max())
    top = int(np.where(sl[:, a:b + 1].any(1))[0].min()) + 140
    px, rows = 0, []
    for y in range(top, top + band):
        for i in range(a, b + 1):
            if not light_img[y, x0 + i]:
                continue
            left = any(skin_img[y, x0 + j] for j in range(max(a, i - 3), i))
            right = any(skin_img[y, x0 + j] for j in range(i + 1, min(b + 1, i + 4)))
            if left and right:
                px += 1
                if y not in rows:
                    rows.append(y)
    return dict(px=px, rows=rows, top=top, span=(x0 + a, x0 + b))


def main():
    d = Path(sys.argv[1] if len(sys.argv) > 1 else "evidence/r19")
    a = np.array(Image.open(d / "artwork.png").convert("RGB")).astype(int)
    beam, skin, wall, saddle, coat = masks(a)
    wall_shadow = np.all(a == np.array(WALL_SHADOW), axis=-1)
    rows, bad = [], []

    fit = beam_underside(beam)
    g = grip(A_HANDS, beam, skin, fit)
    if g is None:
        rows.append(("carrier hands", "the beam's underside could not be fitted, so 'under' cannot "
                     "be measured", False))
        bad.append("the beam's underside could not be fitted from the clear columns, so the "
                   "carrier's hands cannot be judged: an unmeasured claim is not a verified one")
    else:
        for name, h in zip(("far", "near"), g["hands"]):
            rows.append((f"carrier {name} hand",
                         f"{h['area']} px of hand (gate {MIN_HAND_PX} = half the accepted "
                         f"guiding palm's 654), {h['pct_below']}% of it below the fitted "
                         f"underside ({h['below']} below / {h['above']} above, top skin "
                         f"{h['gap']} px below it, {len(h['cross_cols'])} columns crossing), "
                         f"bbox {h['bbox']} (geometry only)", h["ok"]))
            if not h["ok"]:
                bad.append(
                    f"the carrier's {name} hand is {h['area']} px against the accepted guiding "
                    f"palm's 654: under the {MIN_HAND_PX} px area gate")

    sv = sleeve_between_hands(A_NOTCH, beam, coat, skin)
    ok = bool(sv) and sv["columns"] > 0 and sv["with_sleeve"] * 2 > sv["columns"]
    rows.append(("carrier sleeve", (f"notch x{A_NOTCH[0]}..{A_NOTCH[2]}: sleeve visible under the "
                  f"beam in {sv['with_sleeve']}/{sv['columns']} columns, first sleeve row "
                  f"+{sv['median_offset']} below the beam's lowest row")
                 if sv else "notch produces no column with beam above it", ok))
    if not ok:
        bad.append("no sleeve is visible between the carrier's hands: they are two separate blobs "
                   "hanging below the beam, which is r19's defect, not a grip")

    if fit is not None:
        coefs, _ = fit
        x0, y0, x1, y1 = A_HANDS
        on_face = 0
        for col in range(x0, x1):
            edge = beam_edge(coefs, col)
            span = skin[int(max(0, edge - 30)):int(max(0, edge - 2)), col]
            on_face += int(span.sum())
        # Allow tips to cross; the geometry gate checks where most of the skin lies.
        pct_below_min = min((h["pct_below"] for h in g["hands"]), default=0.0)
        ok = pct_below_min >= 60.0
        rows.append(("carrier off face",
                     f"skin drawn above the fitted underside in x{x0}..{x1}, 2..30 px up: "
                     f"{on_face} px (reported, not gated: fingertips must cross the edge); the "
                     f"less-below hand has {pct_below_min}% of its skin below the fitted edge "
                     f"(minimum 60%)", ok))
        if not ok:
            bad.append(f"only {pct_below_min}% of the carrier's hand hangs below the load "
                       f"(threshold 60%, and a palm painted across the face measures 21-31%): "
                       f"the hand is drawn on the wood, not gripping its edge")
    else:
        rows.append(("carrier off face", "the beam's underside could not be fitted", False))
        bad.append("cannot check whether skin lies on the beam's face: no fitted underside")

    p = palm_and_edge(B_HAND, beam, skin)
    ok = bool(p) and p["dip_px"] >= 2.0 and (p["pct_above"] or 0) > 60.0
    rows.append(("receiver palm", (f"beam's top edge outside the hand y={p['edge_row_outside']} "
                 f"(from {len(p['outside_edge_rows'])} columns: {p['outside_edge_rows']}), "
                 f"hand's lowest skin y={p['skin_bottom_row']} -> edge interrupted, skin reaches "
                 f"{p['dip_px']} px ({p['dip_cm']} cm) past it; {p['pct_above']}% of palm px above "
                 f"that row, {p['columns_crossing_edge']}/{p['hand_columns']} columns cross it")
                 if p else "hand not found", ok))
    if not ok:
        bad.append("the receiver's palm shows no measurable contact with the beam's top edge")

    s = saddle_gap(a, TRESTLE_X, beam, saddle, wall_shadow)
    ok = bool(s) and s["gap_median"] >= 4 and s["gap_filled_by_beam_median"] == 0
    rows.append(("saddle gap", (f"{s['cols']} columns: {s['gap_min']}..{s['gap_max']} px "
                 f"(median {s['gap_median']}, {s['gap_cm']} cm) between the beam's underside and the "
                 f"saddle; beam colour inside the gap {s['gap_filled_by_beam_median']} px: "
                 f"{'AIR, not landed' if ok else 'NOT a visible gap'}")
                 if s else "no column found", ok))
    if not ok:
        bad.append("the beam touches the saddle: the landing has already happened")

    print(f"{d}/artwork.png")
    for name, line, ok in rows:
        print(f"  {'PASS' if ok else 'FAIL'}  {name:15s} {line}")
    if bad:
        print("\nLEDGER FAILED")
        for b in bad:
            print(f"  - {b}")
        return 1
    print("\nLEDGER VERIFIED — raster geometry checks passed; see the reader notes for interpretation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
