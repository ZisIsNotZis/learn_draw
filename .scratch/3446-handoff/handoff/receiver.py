"""Figure B, the receiver: upright, one palm flat on the beam's TOP face, guiding it down.

B answers two of the brief's questions by being the opposite of A, and every part of him is drawn to
that end:

  * UPRIGHT (`B_BEND` == 0). Against A's 9 deg of backward lean the two silhouettes disagree about
    weight in the way a reader can see at 1:1, before looking at any hand;
  * ABOVE, NOT UNDER. His guiding palm lies on the beam's top face; his other arm hangs. Nothing of
    his is beneath the load, so there is nowhere for the weight to be coming from him. The published
    slice's hardest-won lesson is here: a hand drawn beside an object's edge says nothing, and a hand
    drawn with the object's own contour cutting across it says everything. So his palm is placed so
    that the beam's TOP contour passes under the heel of the hand and the fingers lie over the edge —
    the beam cuts the skin, it does not sit underneath it.

His head is turned down and towards the beam's end (the trestle), so the direction of travel is on
his face as well as in the beam's tip and the empty saddle.
"""
import math

from . import handoff_grip as G
from . import swatch as P
from . import world as W
from .cel import blob, rect, sharp, smooth, taper
from .figure import elbow, ink, shade, toward

COAT = P.COAT_B


def legs(cel):
    hip = W.B_HIP
    for tag, dx, depth, fill in (("b-leg-far", -W.B_FOOT_DX, W.D["b_trunk"] + 0.6, shade(P.TROUSER_B, 0.86)),
                                 ("b-leg-near", +W.B_FOOT_DX, W.D["b_trunk"] + 0.4, P.TROUSER_B)):
        foot = (W.B_FEET[0] + dx, W.B_FEET[1])
        knee = toward(hip, foot, 0.55)
        spine = [hip, knee, toward(knee, foot, 0.62), (foot[0], foot[1] + 2.8)]
        cel.piece(tag, smooth(taper(spine, [7.2, 6.0, 5.0, 4.6]), 3), depth, fill, ink=ink(fill))
        cel.piece(tag + "-boot", smooth(
            [(foot[0] - 6.2, foot[1] + 2.6), (foot[0] + 5.4, foot[1] + 2.8),
             (foot[0] + 6.2, foot[1] - 0.8), (foot[0] - 5.8, foot[1] - 1.0)], 3),
            depth + 0.2, P.BOOT, ink=ink(P.BOOT))
        cel.piece(tag + "-contact", [(foot[0] - 8.2, W.FLOOR_Y + 0.4), (foot[0] + 8.2, W.FLOOR_Y + 0.4),
                                     (foot[0] + 6.0, W.FLOOR_Y - 2.4), (foot[0] - 7.6, W.FLOOR_Y - 2.4)],
                  W.D["floor"] + 0.6, shade(P.FLOOR, 0.72), ink=None)


def trunk(cel):
    hip, neck = W.B_HIP, W.B_NECK
    sx = W.B_SHOULDER_X
    body = [(hip[0] - 11.0, hip[1] + 1.0), (hip[0] + 11.0, hip[1] + 1.0),
            (sx[1], W.B_SHOULDER_Y), (sx[0], W.B_SHOULDER_Y)]
    cel.piece("b-coat", smooth(body, 3), W.D["b_trunk"], COAT, shade=shade(COAT, 1.10),
              ink=ink(COAT))
    cel.piece("b-hem", rect(hip[0] - 11.6, hip[1] - 8.4, hip[0] + 11.6, hip[1] + 0.8),
              W.D["b_trunk"] + 0.3, shade(COAT, 0.80), ink=None)
    cel.piece("b-front", sharp([(neck[0] - 2.8, W.B_SHOULDER_Y + 0.4),
                                (neck[0] - 0.8, W.B_SHOULDER_Y + 0.4),
                                (hip[0] - 0.6, hip[1] + 1.0), (hip[0] - 2.8, hip[1] + 1.0)]),
              W.D["b_trunk"] + 0.5, shade(COAT, 0.70), ink=None)


def head(cel):
    neck = W.B_NECK
    rx, ry = W.B_HEAD_R
    cx, cy = neck[0] - 2.2, neck[1] + ry - 1.5        # turned towards the beam's end
    cel.piece("b-neck", rect(neck[0] - 4.2, neck[1] - 5.0, neck[0] + 4.2, neck[1] + 1.4),
              W.D["b_trunk"] + 0.2, P.SKIN_SH, ink=ink(P.SKIN_SH))
    cel.piece("b-head", blob((cx, cy), rx, ry, n=22, rot=math.radians(5.0)),
              W.D["b_trunk"] + 0.4, P.SKIN, shade=shade(P.SKIN, 0.90), ink=ink(P.SKIN))
    cel.piece("b-hair", blob((cx + 3.6, cy + 4.2), 6.2, 6.8, n=18, rot=math.radians(-10.0)),
              W.D["b_trunk"] + 0.5, shade(P.COAT_B, 0.60), ink=None)
    cel.piece("b-brow", rect(cx - 6.4, cy + 1.6, cx - 1.8, cy + 2.8), W.D["b_trunk"] + 0.6,
              shade(P.SKIN, 0.55), ink=None)
    cel.piece("b-eye", rect(cx - 5.6, cy - 1.2, cx - 2.8, cy + 0.4), W.D["b_trunk"] + 0.6,
              shade(P.SKIN, 0.45), ink=None)


def arms(cel):
    """The guiding arm reaches out and down to the beam's top face; the other hangs and is empty."""
    out = {}
    # the guiding arm (his far arm, seen past his body at this turn): shoulder -> palm on the beam
    hx = W.B_HAND_X
    shoulder = (W.B_SHOULDER_X[0], W.B_SHOULDER_Y)
    # the wrist sits WELL ABOVE the beam's top edge, so the palm's mass is above it against
    # background and the forearm comes down onto the beam from above. At +2 cm the palm was a 7 px
    # sliver hidden under the sleeve (measured on r13).
    # the wrist sits 11 cm ABOVE the beam's top edge, i.e. clear of it, so the forearm comes down
    # onto the beam from above and the palm's mass is against background. At +8.6 cm the sleeve's
    # own outline still crossed the beam's edge and the palm read as a fringe on the cuff (r16).
    wrist = (hx - 8.6, W.top_y(hx) + W.B_WRIST_ABOVE_TOP_CM)
    e = elbow(shoulder, wrist, (shoulder[0] + 20.0, shoulder[1] + 2.0), W.B_UPPER, W.B_FORE)
    for tag, sh, wr, el, depth, fill in (
            ("b-arm-guide", shoulder, wrist, e, W.D["b_sleeve"] + 0.6, shade(COAT, 0.90)),
            ("b-arm-free", (W.B_SHOULDER_X[1], W.B_SHOULDER_Y),
             (W.B_SHOULDER_X[1] + 3.4, W.B_SHOULDER_Y - 42.0), None, W.D["b_sleeve"], COAT)):
        if el is None:
            el = elbow(sh, wr, (sh[0] + 16.0, sh[1] - 16.0), W.B_UPPER, W.B_FORE)
        spine = [sh, el, toward(el, wr, 0.6), wr]
        cel.piece(tag, smooth(taper(spine, [6.8, 5.8, 5.0, 4.2]), 3), depth, fill, ink=ink(fill))
        if tag != "b-arm-guide":
            # the guiding arm has no cuff: its sleeve tapers to the palm's own heel, so nothing is
            # drawn over the hand (see handoff_grip.guide_hand).
            cel.piece(tag + "-cuff", rect(wr[0] - 4.2, wr[1] - 2.4, wr[0] + 4.2, wr[1] + 2.6),
                      depth + 0.5, shade(fill, 0.72), ink=None)
        out[tag] = dict(elbow=el, wrist=wr, depth=depth, hand_x=hx if "guide" in tag else wr[0])
    # the empty hand: a limp open shape at the end of the free arm, with nothing under it
    wr = out["b-arm-free"]["wrist"]
    cel.piece("b-hand-free", smooth([(wr[0] - 4.4, wr[1] - 3.6), (wr[0] + 3.6, wr[1] - 3.2),
                                    (wr[0] + 3.4, wr[1] + 1.6), (wr[0] - 4.2, wr[1] + 1.8)], 3),
              W.D["b_hand"], P.SKIN, shade=shade(P.SKIN, 0.88), ink=ink(P.SKIN))
    return out


def hands(cel, arms):
    """The guiding palm ON the beam's top face: the beam's top contour cuts across the hand.

    This is the drawing relation the whole frame turns on, so it is built rather than hoped for: the
    palm's own outline spans from `B_PALM_ABOVE_CM` above the beam's upper edge to 3 cm BELOW it, and
    because the palm's depth (18) is behind the beam's (26-27) the engine cuts away everything inside
    the beam's silhouette. What survives on paper is a hand whose fingers lie over the edge and whose
    lower part is hidden behind the beam — a palm resting on a solid, not floating beside it.
    """
    a = arms["b-arm-guide"]
    hx = a["hand_x"]
    G.guide_hand(cel, "b-hand-guide", a["wrist"], hx, W.D["b_hand"], W.top_y(hx))
