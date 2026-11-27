"""The seated seamstress, drawn as cel pieces whose numbers come from `world`.

Every outline is a relation of the joints in `world.py` — hip, knee, ankle, shoulder, neck, head —
plus a width per station. There is no absolute paper coordinate in this file, so the figure cannot
drift from the stool or the machine when one of them moves.

Values are counted, not blended. The apron has exactly three: the hip's mass (darkest, turned away
from the window), the lap's top (lightest, facing it) and the lap's front (between). The legs have
two: near and far. Each is one decision written once, because the failures of builds c0–c41 were
almost all two masses landing on the same value and merging into one shape.
"""
import math

import numpy as np

from . import palette as P
from . import shapes_helper as SH
from . import world as W
from .cutout import Cel, blob, smooth, taper


# ---- small helpers -------------------------------------------------------------------------
def ink(ramp, k=0.46):
    return SH.shade(ramp[1], k)


def shade_of(ramp, k):
    return SH.shade(ramp[1], k)


def toward(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def _ribbon(spine, half_width):
    """A thin closed outline around a polyline: the thread and the needle are drawn this way.

    A stroke would be an authored paint construct and the gate forbids it; a band is geometry the
    depth engine can cut, so the thread can pass in front of a hand and behind a finger.
    """
    pts = [np.asarray(p, dtype=float) for p in spine]
    left, right = [], []
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        t = b - a
        t = t / (np.linalg.norm(t) or 1.0)
        n = np.array([-t[1], t[0]]) * half_width
        left.append(tuple(p + n))
        right.append(tuple(p - n))
    return left + right[::-1]


def elbow(root, hand, pole, upper, fore):
    """Two-bone elbow by the cosine rule; `pole` chooses which side it bends toward."""
    r = np.array(root, dtype=float)
    h = np.array(hand, dtype=float)
    chord = h - r
    span = float(np.linalg.norm(chord))
    if span > upper + fore - 1e-6 or span < abs(upper - fore) + 1e-6:
        raise ValueError(f"cannot reach: span {span:.2f} vs {upper:.1f}+{fore:.1f}")
    axis = chord / span
    base = r + axis * ((upper * upper - fore * fore + span * span) / (2 * span))
    height = math.sqrt(max(0.0, upper * upper - float(np.linalg.norm(base - r)) ** 2))
    out = np.array(pole, dtype=float) - base
    out = out - axis * float(out @ axis)
    if np.linalg.norm(out) < 1e-9:
        out = np.array([0.0, -1.0])
    return tuple(base + out / np.linalg.norm(out) * height)


# ---- legs ----------------------------------------------------------------------------------
def far_leg(cel):
    apron, sock = P.APRON, P.SOCKS
    cel.piece("far-thigh", smooth(taper([W.HIP, (-18.0, 51.0), W.KNEE_FAR], [8.4, 8.0, 6.2]), 3),
              W.D["far_thigh"], shade_of(apron, 0.98), ink=ink(apron))
    cel.piece("far-shin", smooth(taper([W.KNEE_FAR, (-42.0, 30.0), W.ANKLE_FAR],
                                       [6.4, 5.2, 3.9]), 3),
              W.D["far_shin"], shade_of(sock, 0.72), ink=ink(sock))
    py = W.FAR_SOLE               # the sole's own plane, not a number typed again
    cel.piece("far-shoe", smooth([(-41.6, py + 4.8), (-48.0, py + 4.2), (-56.4, py + 2.4),
                                  (-57.4, py + 0.5), (-57.0, py), (-41.2, py)], 3),
              W.D["far_shoe"], shade_of(P.SHOE, 0.82), ink=ink(P.SHOE))


def near_leg(cel):
    apron, sock = P.APRON, P.SOCKS
    cel.piece("near-thigh", smooth(taper([(W.HIP[0] + 1.0, W.HIP[1] + 0.2), (-17.0, 50.8), W.KNEE],
                                         [8.2, 8.4, 7.4]), 3),
              W.D["near_thigh"], shade_of(apron, 0.86), ink=ink(apron))
    cel.piece("near-shin", smooth(taper([W.KNEE, (-34.0, 30.0), W.ANKLE], [7.2, 5.6, 4.4]), 3),
              W.D["near_shin"], shade_of(sock, 1.06), ink=ink(sock))
    ny = W.NEAR_SOLE + 0.9        # the sole's top; the sole's underside is NEAR_SOLE itself
    cel.piece("near-shoe", smooth([(-38.4, 9.8), (-44.0, 7.0), (-50.4, 5.0), (-52.4, 4.2),
                                   (-52.6, ny), (-44.0, ny - 0.4), (-38.0, ny), (-36.4, 6.2)], 3),
              W.D["near_shoe"], P.SHOE[1], ink=ink(P.SHOE))
    cel.piece("shoe-sole", [(-52.6, ny), (-44.0, ny - 0.4), (-38.0, ny), (-38.2, W.NEAR_SOLE),
                            (-44.0, W.NEAR_SOLE), (-52.4, W.NEAR_SOLE)],
              W.D["near_shoe"] + 0.6, SH.shade(P.SHOE[0], 1.05), ink=None)


# ---- the seated mass: hip, lap, hem --------------------------------------------------------
def seat_shadow(cel):
    """The shadow her body and the stool throw on the floor, away from the window.

    Without it the stool is a thing she happens to be in front of; with it, the light and the seat
    are one fact. Both lie on the floor's own depth, so nothing can be occluded by them wrongly.
    """
    cel.piece("shadow-figure", [(-46.0, 0.7), (10.0, 0.7), (16.0, 4.2), (-34.0, 4.6)],
              W.D["floor"] + 1.6, SH.shade(P.SHADOW[1], 0.82), ink=None)
    cel.piece("shadow-stool-cast", [(-4.0, 0.7), (16.0, 0.7), (20.0, 3.0), (0.0, 3.2)],
              W.D["floor"] + 1.8, SH.shade(P.SHADOW[1], 0.88), ink=None)


def hips(cel):
    """The seat mass: buttocks and pelvis, sitting ON the stool's plane.

    Its underside is `SEAT_H` and its outline stops short of the stool's back edge, so the seat
    board shows on both sides of her — in front of the thigh and behind the hip. That one relation
    is what says *sitting on* rather than *standing in front of*.
    """
    apron = P.APRON
    seat = W.SEAT_H
    outline = smooth([(2.0, seat + 0.2), (-5.6, seat + 0.3), (-11.6, seat + 1.6),
                      (-12.4, seat + 7.6), (-9.0, seat + 14.6), (-2.0, seat + 19.0),
                      (4.8, seat + 17.0), (7.0, seat + 9.0), (6.0, seat + 1.0)], 3)
    # The darkest of the apron's three values: it faces away from the window.
    cel.piece("hip-mass", outline, W.D["hip"], shade_of(apron, 0.92), ink=ink(apron))


def lap(cel, w4=True):
    """The apron over the lap: a top plane and a front plane meeting at the knee.

    A horizontal thigh has a surface facing the window and a face turning away from it, so the lap
    is two planes. One outline with a shade cell cannot do that — built in c27 and the whole lap
    stayed one value and read as a bag — and the two planes are also what makes the front edge an
    edge rather than a drawn line.

    `w4=False` is the control: no top plane at all, so the cloth's only form is a fall from the
    waist and the thighs are two masses under it. Nothing else differs between the two builds.
    """
    apron = P.APRON
    seat = W.SEAT_H
    if not w4:
        curtain = smooth([(8.0, seat + 22.0), (-4.0, seat + 24.0), (-13.6, seat + 15.0),
                          (-14.2, seat - 10.0), (-2.0, seat - 12.6), (8.6, seat - 8.0)], 3)
        cel.piece("apron-curtain", curtain, W.D["apron_back"] + 0.5, shade_of(apron, 0.90),
                  ink=ink(apron))
        return
    kx, ky = W.KNEE[0] + 2.0, W.KNEE[1] + 7.0
    # A slab with four corners: the top edge runs level from the waist to just above the knee, the
    # front edge is vertical at the knee, the underside runs back level to the hip. The first
    # attempt traced the thigh's rounded capsule, which bulged round the slab and read as a bag.
    top_y = seat + 16.6          # 61.6: above the thigh's own top (50.8 + 9.2), so nothing bulges
    bot_y = seat + 5.2           # 50.2: the lap's floor, just under the knee's centre
    lap_top = [(2.0, top_y), (-9.0, top_y + 0.6), (-20.0, top_y - 0.4), (kx, ky + 1.0),
               (kx + 0.2, bot_y), (-10.0, bot_y + 0.4), (2.0, bot_y + 1.2)]
    # The lap is the apron's own cloth, so its face keeps the apron's value; what the light does is
    # catch its top edge. Painted as one pale wedge (c48) the lap read as a sheet of paper laid on
    # her knees, which is the opposite of a mass.
    cel.piece("lap-top", lap_top, W.D["lap"], shade_of(apron, 1.02), ink=ink(apron))
    cel.piece("lap-lit-edge", [(2.2, top_y), (-9.0, top_y + 0.6), (-20.0, top_y - 0.4),
                               (kx, ky + 1.0), (kx - 0.6, ky - 0.4), (-19.4, top_y - 2.4),
                               (-9.0, top_y - 1.4), (2.2, top_y - 2.0)],
              W.D["lap"] + 0.1, SH.shade(apron[2], 1.30), band=0.0, ink=None)
    # The lap's front edge gets its weight from a crease, not from trim. A gold band here was built
    # three ways (on the top surface in c39 and c43, on the vertical face in c44-c47) and every one
    # of them read as a pocket or a tab, because a saturated patch on cloth is a pocket. The seam
    # colour stays where it belongs: on the sewing machine's own seam line.
    # The hem: a navy band down the knee's vertical face. This is the fourth colour tried for this
    # edge — gold (c39/c43/c44), the apron's own dark (c48), apron plus a lit top edge (c49) — and
    # the first that stays an edge: gold read as a pocket, and the apron's own colours merged with
    # the thigh below. A hem is a *different material* at the edge, so it is a different value.
    cel.piece("hem-front", [(kx + 0.6, ky + 0.8), (kx + 0.6, bot_y + 0.2),
                            (kx - 2.2, bot_y + 0.2), (kx - 2.2, ky + 0.2)],
              W.D["hem"], P.NAVY[1], ink=ink(P.NAVY))


# ---- trunk, collar, head -------------------------------------------------------------------
def trunk(cel):
    shirt = P.SHIRT
    apron = P.APRON
    seat = W.SEAT_H
    back = smooth([(6.6, seat + 8.0), (7.4, seat + 22.0), (4.8, seat + 38.0),
                   (W.NECK[0] + 2.6, W.NECK[1] - 1.0), (W.NECK[0] - 1.0, W.NECK[1] + 1.6)], 3)
    front = smooth([(-1.2, seat + 17.0), (-1.6, seat + 30.0), (-2.6, seat + 42.0),
                    (W.NECK[0] + 1.0, W.NECK[1] - 4.0), (W.NECK[0] + 0.4, W.NECK[1] - 0.6)], 3)
    cel.piece("torso", back + list(reversed(front)), W.D["torso"], shirt[1], ink=ink(shirt))
    # The bib lies ON the torso's front face: the same front polyline, pushed forward a hair.
    bib_front = [(x - 0.7, y) for x, y in front[1:-1]]
    bib_back = [(x + 0.2, y) for x, y in front[1:-1]]
    cel.piece("apron-bib", bib_front + list(reversed(bib_back)), W.D["bib"],
              shade_of(apron, 1.16), ink=ink(apron))
    # No strap. A strap over the shoulder is the one part of a pinafore a straight profile cannot
    # show: the line from the bib's top to the back's top passes through the neck, and drawn as a
    # band it split the neck in two (build c53 at 3x). The bib alone reads as an apron front.
    # The collar sits UNDER the neck, not round it: drawn as a band from the shoulder line up to
    # the jaw's base, behind the neck in depth. Wrapped round the neck as a strap it read as a
    # choker with a cross on it (build c45).
    # The collar: a yoke across the shoulders, from the back's line forward, with the neck rising
    # out of it. Behind the neck in depth and wider than the neck is thick, so the head sits on a
    # body and not on a stalk.
    cel.piece("collar", [(W.NECK[0] + 0.4, W.NECK[1] - 6.2), (W.NECK[0] + 7.6, W.NECK[1] - 7.2),
                         (W.NECK[0] + 8.6, W.NECK[1] - 4.2), (W.NECK[0] + 0.2, W.NECK[1] - 3.0)],
              W.D["collar"] - 1.2, P.COLLAR[1], ink=ink(P.COLLAR))


def head(cel):
    skin = P.SKIN
    hair = P.HAIR
    cx, cy = W.HEAD_C
    # Hair behind the head. It starts behind the profile line, so the face is never covered, and it
    # is behind the skull in depth, so the engine cuts it wherever the skull is in front.
    # Hair: one mass covering the crown and the whole back of the head down to the nape, drawn
    # BEFORE the skull and behind it in depth, so its front edge is what the skull cuts. It is
    # 1.2 cm larger than the skull everywhere except the face, which is why it reads as hair over
    # a head instead of a cap sitting on one.
    cel.piece("hair-back", smooth([(cx - 3.6, cy + 8.2), (cx + 0.4, cy + 11.2),
                                   (cx + 3.6, cy + 8.2), (cx + 5.4, cy + 1.6),
                                   (cx + 5.0, cy - 6.0), (cx + 2.4, cy - 9.8),
                                   (cx - 1.2, cy - 10.2), (cx - 4.2, cy - 7.0),
                                   (cx - 5.0, cy - 1.0)], 3),
              W.D["hair_back"], hair[1], ink=ink(hair))
    # the bun, low at the nape: the clearest read of "tied back for work" in a profile
    cel.piece("bun", blob((cx + 4.6, cy - 7.0), 3.6, 3.2, 18), W.D["bun"], hair[1],
              ink=ink(hair))
    # The skull: an egg with its long axis upright, the jaw forward of the neck, the chin 9 cm
    # under the eye line. The first one was 22 cm tall and read as a long oval.
    skull = smooth([(cx - 4.4, cy + 8.4), (cx - 0.6, cy + 10.0), (cx + 3.4, cy + 7.0),
                    (cx + 4.6, cy + 1.0), (cx + 4.0, cy - 5.0), (cx + 1.4, cy - 8.0),
                    (cx - 2.4, cy - 8.4), (cx - 5.4, cy - 4.4), (cx - 6.2, cy + 1.2),
                    (cx - 6.0, cy + 4.4)], 3)
    cel.piece("face", skull, W.D["head"], skin[1], ink=ink(skin))
    # the jaw's shadow: a small dark cell under the cheekbone, which is what makes an oval read as
    # a face turned slightly away instead of as a flat mask
    cel.piece("jaw-shade", [(cx - 5.8, cy - 1.0), (cx - 1.0, cy - 2.2), (cx + 1.0, cy - 5.0),
                            (cx - 2.6, cy - 8.0), (cx - 5.0, cy - 4.4)],
              W.D["head"] + 0.2, SH.shade(skin[0], 1.10), ink=None)
    cel.piece("nose", [(cx - 6.2, cy + 2.6), (cx - 8.0, cy + 0.2), (cx - 6.6, cy - 0.8),
                       (cx - 6.0, cy - 0.6)], W.D["face"] + 0.3, skin[1], ink=ink(skin))
    # The eye looks DOWN at the needle she is holding: the lash line is tilted, its outer end low,
    # and the iris sits at the lower corner. That tilt is what carries the gaze, and the gaze is
    # what ties the head to the action (the supervisor's note on c54: the eye did not lead to the
    # work).
    ex, ey = cx - 3.4, cy + 1.4
    cel.piece("eye", [(ex - 1.8, ey + 0.4), (ex - 0.6, ey + 1.0), (ex + 1.0, ey + 0.2),
                      (ex + 0.9, ey - 0.6), (ex - 0.7, ey - 0.5)],
              W.D["face"] + 0.6, SH.shade(P.HAIR[0], 0.9), ink=None)
    cel.piece("lash", [(ex - 1.9, ey + 0.6), (ex + 1.2, ey + 0.8), (ex + 1.2, ey + 0.2),
                       (ex - 1.9, ey + 0.0)], W.D["face"] + 0.8, SH.shade(P.HAIR[0], 0.7),
              ink=None)
    cel.piece("brow", [(ex - 1.8, ey + 2.4), (ex + 1.2, ey + 2.9), (ex + 1.1, ey + 2.2),
                       (ex - 1.8, ey + 1.9)], W.D["face"] + 0.5, SH.shade(P.HAIR[0], 0.8),
              ink=None)
    cel.piece("mouth", [(cx - 6.1, cy - 3.2), (cx - 4.5, cy - 3.0), (cx - 4.5, cy - 3.7),
                        (cx - 6.1, cy - 3.8)], W.D["face"] + 0.5, P.LIPS[1], ink=None)
    # The fringe lies ON the forehead and stops above the brow. The first version came down over
    # the eye and the face read as a helmet with a slit.
    cel.piece("fringe", smooth([(cx - 7.0, cy + 7.0), (cx - 1.0, cy + 11.6), (cx + 2.8, cy + 8.4),
                                (cx - 1.0, cy + 7.2), (cx - 5.2, cy + 5.6), (cx - 7.2, cy + 5.4)],
                               3),
              W.D["hair_front"], hair[1], ink=ink(hair))



# ---- arms --------------------------------------------------------------------------------
# Adult segment lengths, in centimetres. At 28+25 the arm could not reach the machine bed at all,
# and the solver refused rather than drawing a stretched arm (build c2): span 55.9 against 53.
UPPER, FORE = 32.0, 27.0
def arms(cel):
    # The action is threading a needle, so both hands are lifted to it and the needle, the thread
    # and the spool are the three objects the picture turns on. Where the hands go is `world`'s
    # decision (`HAND_NEEDLE`, `HAND_THREAD`), placed as relations of the chin and the chest: a
    # needle held up to be looked at is a hand's width under the chin, in front of the breastbone.
    # Built with both hands flat on the bed first (c0-c54), the frame read as a woman resting her
    # hands on a table: correct anatomy, no action.
    skin = P.SKIN
    shirt = P.SHIRT
    plan = (
        ("near", (W.SHOULDER[0] + 2.2, W.SHOULDER[1] - 2.6), W.HAND_NEEDLE,
         (W.SHOULDER[0] + 6.0, W.SHOULDER[1] - 24.0), W.D["near_arm"], W.D["near_hand"]),
        ("far", (W.SHOULDER[0] - 5.4, W.SHOULDER[1] - 1.4), W.HAND_THREAD,
         (W.SHOULDER[0] - 10.0, W.SHOULDER[1] - 22.0), W.D["far_arm"], W.D["far_hand"]),
    )
    results = {}
    for side, shoulder, hand, pole, depth, hand_depth in plan:
        el = elbow(shoulder, hand, pole, UPPER, FORE)
        results[side] = dict(shoulder=shoulder, elbow=el, hand=hand,
                             upper=math.dist(shoulder, el), fore=math.dist(el, hand))
        cut = toward(shoulder, el, 0.96)
        cel.piece(f"sleeve-{side}", smooth(taper([shoulder, toward(shoulder, el, 0.55), cut],
                                                 [4.9, 4.4, 3.9]), 3),
                  depth, shirt[1] if side == "near" else shade_of(shirt, 0.84), ink=ink(shirt))
        wrist = toward(el, hand, 0.86)
        cel.piece(f"forearm-{side}", smooth(taper([el, toward(el, wrist, 0.55), wrist],
                                                  [3.6, 3.2, 2.6]), 3),
                  depth, skin[1] if side == "near" else shade_of(skin, 0.86), ink=ink(skin))
        d = np.array(hand, dtype=float) - np.array(wrist, dtype=float)
        d = d / np.linalg.norm(d)
        n = np.array([-d[1], d[0]])
        p0 = np.array(wrist, dtype=float)
        pad = [tuple(p0 - n * 2.2 - d * 0.2), tuple(p0 + n * 2.0 + d * 0.2),
               tuple(p0 + n * 1.6 + d * 4.4), tuple(p0 - n * 1.6 + d * 4.6)]
        cel.piece(f"hand-{side}", pad, hand_depth,
                  skin[1] if side == "near" else shade_of(skin, 0.90), ink=ink(skin))
        thumb = [tuple(p0 - n * 2.2 - d * 0.2), tuple(p0 - n * 3.6 + d * 1.6),
                 tuple(p0 - n * 2.4 + d * 3.4), tuple(p0 - n * 1.4 + d * 2.6)]
        cel.piece(f"thumb-{side}", thumb, hand_depth - 0.3,
                  skin[1] if side == "near" else shade_of(skin, 0.90), ink=ink(skin))
    # two fingers pinching the needle: the grip is what says the needle is being held, not passed
    gx, gy = W.HAND_NEEDLE
    for i, off in enumerate((-0.9, 0.9)):
        cel.piece(f"grip-finger-{i}", [(gx + off - 0.5, gy + 0.4), (gx + off + 0.5, gy + 0.6),
                                       (gx + off + 0.6, gy + 3.4), (gx + off - 0.4, gy + 3.2)],
                  hand_depth + 0.4 + 0.1 * i, skin[1], ink=ink(skin))
    return results


def action(cel):
    # The three objects that make the action legible, in the order a reader finds them: the spool on
    # the bed, the thread running up from it, and the needle standing in her fingers with the
    # thread's end at its eye. Drawn AFTER the hands so the thread can pass in front of them, and
    # given depths of its own so the engine, not the order, decides what it crosses.
    thread = P.THREAD
    iron = P.IRON
    sx, sy = W.SPOOL
    # the spool: a bobbin of thread, standing on the machine's bed
    cel.piece("spool", [(sx - W.SPOOL_R, sy), (sx + W.SPOOL_R, sy),
                        (sx + W.SPOOL_R * 0.8, sy + 4.6), (sx - W.SPOOL_R * 0.8, sy + 4.6)],
              W.D["spool"], thread[1], ink=ink(thread))
    for i in range(3):
        yy = sy + 0.9 + i * 1.3
        cel.piece(f"spool-thread-{i}", [(sx - W.SPOOL_R * 0.95, yy), (sx + W.SPOOL_R * 0.95, yy),
                                        (sx + W.SPOOL_R * 0.95, yy + 0.5),
                                        (sx - W.SPOOL_R * 0.95, yy + 0.5)],
                  W.D["spool"] + 0.3, SH.shade(thread[2], 1.0), ink=None)
    cel.piece("spool-flange", [(sx - W.SPOOL_R * 1.2, sy + 4.4), (sx + W.SPOOL_R * 1.2, sy + 4.4),
                               (sx + W.SPOOL_R * 1.2, sy + 5.2), (sx - W.SPOOL_R * 1.2, sy + 5.2)],
              W.D["spool"] + 0.4, SH.shade(P.WOOD[1], 1.10), ink=ink(P.WOOD))
    # the thread: from the spool's top, up in a slack curve to the eye of the needle. Two segments
    # of a thin band, because one straight line from the bed to her hand is a wire, not thread.
    top = (sx, sy + 5.0)
    eye = W.NEEDLE_EYE
    grip = W.THREAD_END          # where her far hand pinches the thread
    mid = ((top[0] + grip[0]) / 2 - 5.0, (top[1] + grip[1]) / 2 + 0.6)
    # 0.16 cm half-width is ~0.9 px at this scale: a thread, and still a continuous band rather
    # than a hairline that the rasteriser breaks. At 0.42 it was a plank (build d2).
    cel.piece("thread", _ribbon([top, mid, grip], 0.11), W.D["thread"], thread[1], ink=None)
    # The short end in her fingers, angled at the eye: the thread she is about to push through it.
    cel.piece("thread-end", _ribbon([grip, (grip[0] + 2.0, grip[1] - 0.8), eye], 0.10),
              W.D["thread"] + 0.2, thread[2], ink=None)
    # the far hand's two fingers, over the thread: a pincer, which is the one hand shape that says
    # "holding a thread" rather than "resting a hand"
    fx, fy = grip
    for i, dx in enumerate((-0.6, 0.8)):
        cel.piece(f"pincer-{i}", [(fx + dx - 0.5, fy + 0.4), (fx + dx + 0.5, fy + 0.4),
                                  (fx + dx + 0.45, fy + 4.2), (fx + dx - 0.5, fy + 4.0)],
                  W.D["thread"] + 0.6, SH.shade(P.SKIN[1], 1.06), ink=ink(P.SKIN))
    # the needle: a thin steel spike standing in her grip, its eye a dark slot just above her fingers
    tip = W.NEEDLE_TOP
    cel.piece("needle-held", _ribbon([(W.HAND_NEEDLE[0], W.HAND_NEEDLE[1] - 1.0), eye, tip], 0.13),
              W.D["needle_held"], P.NEEDLE[2], ink=ink(P.NEEDLE))
    cel.piece("needle-eye", [(eye[0] - 0.22, eye[1] + 0.55), (eye[0] + 0.22, eye[1] + 0.55),
                             (eye[0] + 0.22, eye[1] - 0.35), (eye[0] - 0.22, eye[1] - 0.35)],
              W.D["needle_held"] + 0.5, SH.shade(iron[0], 0.8), ink=None)
    _ = iron
