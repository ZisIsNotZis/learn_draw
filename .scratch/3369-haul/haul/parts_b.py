"""Figure B: the person two steps down, face up the flight, both hands on the mattress's lower end.

B is the opposite test to A. A's job was a grip read from behind; B's job is a *body* read from the
front, because "are these two people moving this together, and is it heavy" is decided by B's legs
and arms agreeing: the trailing foot one step up, the front foot planted, the trunk leaning back
under the load with straight arms — the stance of somebody holding rather than presenting.

B's face is turned up the flight. At 2.6 px/cm a head is 47 px tall, so a face can hold exactly
two marks — a brow and the eye socket's dark — and anything more becomes a mask.
"""
from . import parts_grip as G
from . import swatch as P
from . import world as W
from .cel import blob, sharp, smooth, taper
from .figure import elbow, ink, shade, toward
from .tube import limb

COAT = P.COAT_B


def boots(cel):
    y = W.B_TREAD
    xf = W.B_FOOT_FRONT[0]
    cel.piece("b-boot-front", smooth([(xf - 9.0, y + 2.6), (xf + 4.0, y + 2.8),
                                      (xf + 4.8, y - 0.6), (xf - 8.6, y - 0.8)], 3),
              W.D["b_boot"], P.BOOT, ink=ink(P.BOOT))
    xb = W.B_FOOT_BACK[0]
    cel.piece("b-boot-back", smooth([(xb - 8.4, y + 2.4), (xb + 3.4, y + 2.6),
                                     (xb + 4.0, y - 0.8), (xb - 8.0, y - 1.0)], 3),
              W.D["b_boot_far"], shade(P.BOOT, 0.88), ink=ink(P.BOOT))
    # the soles' lit edge: both boots stand on the tread, so both catch its nosing light
    cel.piece("b-sole-front", sharp([(xf - 9.0, y - 0.8), (xf + 4.8, y - 0.6),
                                     (xf + 4.8, y - 1.8), (xf - 9.0, y - 2.0)]),
              W.D["b_boot"] + 0.2, shade(P.BOOT, 1.3), ink=None)


def legs(cel):
    hip = W.B_HIP
    front = W.B_FOOT_FRONT
    back = W.B_FOOT_BACK
    # R14: the legs were straight lines from hip to foot, so a figure carrying seven stone read as
    # standing in a doorway. Each leg now goes hip -> knee -> ankle with the knee at its own joint,
    # and the knee sits forward of the hip-foot chord because the hip is 7 cm lower than a standing
    # figure's. That forward knee is the whole of "this person is holding something heavy".
    kf = W.B_KNEE_FRONT
    kb = W.B_KNEE_BACK
    near = [hip, kf, toward(kf, front, 0.35), (front[0] + 1.0, front[1] + 2.0)]
    far = [hip, kb, toward(kb, back, 0.35), (back[0] + 1.0, back[1] + 2.0)]
    cel.piece("b-leg-far", smooth(taper(far, [7.4, 6.4, 5.4, 4.6]), 3), W.D["b_leg_far"],
              shade(P.TROUSER_B, 0.88), ink=ink(P.TROUSER_B))
    cel.piece("b-leg-near", smooth(taper(near, [7.6, 6.6, 5.4, 4.6]), 3), W.D["b_leg"],
              P.TROUSER_B, ink=ink(P.TROUSER_B))
    # the knee break: one bright short band ON the joint, the reason the near leg reads as bent
    kx, ky = kf
    cel.piece("b-knee", sharp([(kx - 4.2, ky + 2.2), (kx + 4.0, ky + 2.0),
                               (kx + 4.0, ky - 1.2), (kx - 4.2, ky - 1.0)]),
              W.D["b_leg"] + 0.2, shade(P.TROUSER_B, 1.4), ink=None)


def body(cel):
    hip = W.B_HIP
    # a short work jacket: B is the one doing the holding, and a short garment keeps the bent
    # knee and the stride visible where a long coat would hide them
    jacket = [(hip[0] + 8.0, hip[1] - 2.0), (hip[0] - 7.8, hip[1] - 2.0),
              (W.B_SHOULDER_BACK[0] - 1.2, W.B_SHOULDER_BACK[1] - 1.2),
              (W.B_SHOULDER_FRONT[0] + 2.4, W.B_SHOULDER_FRONT[1] + 0.2)]
    cel.piece("b-jacket", smooth(jacket, 3), W.D["b_coat"], COAT,
              shade=shade(COAT, 1.14), ink=ink(COAT))
    cel.piece("b-hem", sharp([(hip[0] + 8.2, hip[1] - 1.8), (hip[0] - 8.0, hip[1] - 1.8),
                              (hip[0] - 8.0, hip[1] - 4.8), (hip[0] + 8.2, hip[1] - 4.8)]),
              W.D["b_coat"] + 0.4, shade(COAT, 0.68), ink=None)
    # the zip: one line on the far side, so it cannot read as a second lapel
    cel.piece("b-zip", sharp([(hip[0] + 3.0, hip[1] - 1.6), (hip[0] + 3.8, hip[1] - 1.6),
                              (W.B_SHOULDER_FRONT[0] + 3.4, W.B_SHOULDER_FRONT[1] - 5.0),
                              (W.B_SHOULDER_FRONT[0] + 2.6, W.B_SHOULDER_FRONT[1] - 5.0)]),
              W.D["b_coat"] + 0.5, shade(COAT, 0.62), ink=None)


def arms_and_grip(cel):
    back, front = W.B_SHOULDER_BACK, W.B_SHOULDER_FRONT
    # R16: the grip is built first, in the slab's own frame, and the arm is solved to its wrist —
    # the same construction as A's, because the two carriers hold one edge of one slab.
    # R24 (r12): B's knuckles sit at mid-band (2.10 cm of a 4.23 cm band), which is where r21b's own
    # argument put them; A keeps 1.10, which is the value that reads as a hand at his smaller grip.
    # Measured, not chosen: see parts_grip.knuckle_cm.
    # R27: 0.950 -> 0.902, 5 cm inboard of the load's end roll, where the board's full width sits
    # over B's fingers instead of curving away from them. The owner's read of v15 was that this grip
    # still looked like a fist emerging from the side of the sleeve; the roll was half the reason and
    # the cuff reaching past the wrist was the other half (see the sleeve, below).
    grip = G.hand(cel, "b", 0.902, base=G.GRIP_DEPTH["b"], mirror=-1.0, knuckle=2.10)
    wrist = grip["wrist"]
    near_hand = wrist
    far_hand = W.B_HAND_FAR
    el_far = elbow(back, far_hand, (back[0] - 12.0, back[1] - 22.0), 31.0, 27.0)
    # R2: the pole pulled the elbow to the +x side, and a forearm that tall passes straight across
    # B's own face — the head is only 15 cm above the shoulder line. The pole now sits out on the
    # load's side and low, so the elbow is at the hip and the forearm rises diagonally to the slab,
    # leaving the face clear. (Measured, not guessed: the first build drew B's eye inside his own
    # sleeve.)
    el_near = elbow(front, near_hand, (front[0] - 2.0, front[1] - 30.0), 31.0, 27.0)
    for side, sh, el, hand, depth, tone in (
            ("far", back, el_far, far_hand, W.D["b_arm_far"], shade(COAT, 0.86)),
            # R14: a value step on the near sleeve was tried and REJECTED — at 1.22 the sleeve read
            # as a separate grey garment on a brown jacket, which is a worse error than the one it
            # fixed. The sleeve stays the coat's own value, and the bend has to be legible from the
            # outline alone. The outline fix is the fillet (`haul/tube.py`), not the value.
            ("near", front, el_near, near_hand, W.D["b_arm"], COAT)):
        # R14: `taper` on a three-station spine offsets each run along its OWN normal, so at the
        # elbow the two inner side lines do not meet — the polygon between them is filled and
        # `smooth` rounds the notch away. `limb` fillets the spine at the joint, so the width stays
        # the nominal width through the turn. Straight runs are unchanged (probe_tube.py checks it).
        # R27: the NEAR sleeve stops 12 % of the forearm short of the wrist. It used to run to the
        # wrist itself and `limb`'s fillet adds a cap ~3 cm past its last station, so the drawn cuff
        # ended INSIDE the palm's silhouette and covered the lower half of the hand -- measured on v15
        # at 8x, the grip read as a brown wedge emerging from a brown sleeve (the owner: "like a fist
        # coming out of the side"). The hand is nearer in depth than the sleeve, but a cap that reaches
        # past the wrist has nothing of the hand left to cover. Same fix, same reason, as A's arm.
        # R29 (r16): the FAR sleeve also stops short now (0.80 of the elbow->wrist chord). The far
        # hand is not drawn (R1), but the arm still ran to its station, and `limb`'s fillet adds a cap
        # ~3 cm past the last one -- which came out ON the load's upper contour as a 31 px dark island
        # of exactly `shade(COAT, 0.86)` at x381-393 y309-312. That is the same "detached brown wedge
        # above the load, joined to no sleeve" R1 removed the far hand to avoid, arriving from the arm
        # instead. A blind read of r14 named it as the one thing on the upper face it could not
        # identify ("reads as a knot or shadow, not a hand"). Shortened: measured 0 px of that tone
        # left on the top band, and the arm now ends behind the load's own edge.
        last = toward(el, hand, 0.80) if side == "far" else toward(el, hand, 0.88)
        cel.piece(f"b-arm-{side}", smooth(limb([toward(sh, el, 0.42), el, last],
                                               [4.8, 4.0, 2.8], radius=6.0, steps=5), 3),
                  depth, tone, ink=None if side == "far" else ink(COAT))
    # R16 (r6): B's hand had the same construction as A's and met the same reading — "a mitten
    # beside the slab's end". He grips the same edge of the same slab the same way, so he uses the
    # same grip (parts_grip.py); only the mirrored side and the value differ. The bright cuff that
    # defined the wrist is gone: on r5 it drew a pale oval between sleeve and hand, which is what
    # a reader named as the hand sitting *beside* the load rather than on it.
    # R1: B's far hand is NOT drawn, for the reason R7 already applied to A's far arm. It sat at
    # depth 17.5, behind the load at 20, so only the tips came clear of the slab's upper contour —
    # and on paper that is a detached brown wedge 22 x 9 px above the load, joined to no sleeve.
    # All three cold readers stopped on it and none could name it: "a detached brown wedge resting
    # on the object's top contour"; "too high to belong to either visible hand"; "a small object on
    # the load, and I cannot say what it is". A hand that can only be seen as debris is not drawn.
    fx, fy = far_hand  # kept: the second grip point still fixes where the far fingers WOULD be
    return dict(near=el_near, far=el_far)


def head(cel):
    hx, hy = W.B_HEAD
    # B looks UNDER the slab, up the flight at A: the head is tilted back, so the cap's peak
    # points up-left and the jaw is the leading edge
    cel.piece("b-cap", smooth([(hx - 6.0, hy + 3.0), (hx - 4.4, hy + 8.6), (hx + 3.4, hy + 9.8),
                               (hx + 8.0, hy + 4.4), (hx + 7.0, hy + 2.0)], 3),
              W.D["b_cap"], P.HAT_B, ink=ink(P.HAT_B))
    cel.piece("b-cap-peak", sharp([(hx + 5.0, hy + 3.6), (hx + 11.4, hy + 5.2),
                                   (hx + 11.0, hy + 3.0), (hx + 4.8, hy + 1.8)]),
              W.D["b_cap"] + 0.3, shade(P.HAT_B, 0.78), ink=ink(P.HAT_B))
    cel.piece("b-face", smooth([(hx - 3.0, hy + 4.0), (hx + 5.4, hy + 4.6),
                                (hx + 7.2, hy - 0.6), (hx + 4.4, hy - 5.4),
                                (hx - 1.4, hy - 5.0), (hx - 3.8, hy - 0.4)], 3),
              W.D["b_head"], P.SKIN, ink=ink(P.SKIN))
    # exactly two marks: the brow line, and the eye socket turned away from the wall's light
    cel.piece("b-brow", sharp([(hx - 0.6, hy + 2.4), (hx + 5.0, hy + 3.0),
                               (hx + 5.0, hy + 1.8), (hx - 0.6, hy + 1.2)]),
              W.D["b_head"] + 0.5, shade(P.SKIN, 0.58), ink=None)
    cel.piece("b-eye", sharp([(hx + 1.2, hy + 0.4), (hx + 4.4, hy + 0.6),
                              (hx + 4.2, hy - 1.0), (hx + 1.2, hy - 1.2)]),
              W.D["b_head"] + 0.6, ink(P.HAT_B), ink=None)
    # the jaw's shadow, one plane change: the reason the head is not a disc
    cel.piece("b-jaw", smooth([(hx + 6.4, hy - 2.0), (hx + 4.0, hy - 5.6), (hx - 0.6, hy - 4.6),
                               (hx + 0.4, hy - 2.4)], 3), W.D["b_head"] - 0.2,
              shade(P.SKIN, 0.76), ink=None)
    # R1: the collar was a dark mass across hy-5.6..-13.6, i.e. directly under the chin, with bare
    # neck BELOW it and the jacket's shoulder line another 6 cm further down. Drawn that way it read
    # as a knob between head and body: "a separately outlined rounded dark mass directly on top of
    # the neck… reads oddly", "the head reads as balanced on a knob". A collar belongs at the
    # garment's neckline, so the neck is now one tube from the jaw down to the jacket, and the
    # collar sits on its bottom third where the shoulders are.
    cel.piece("b-neck", smooth([(hx - 3.2, hy - 26.0), (hx + 2.6, hy - 26.0),
                                (hx + 3.0, hy - 5.0), (hx - 3.0, hy - 5.0)], 3),
              W.D["b_neck"], shade(P.SKIN, 0.7), ink=None)
    cel.piece("b-collar", smooth([(hx - 4.6, hy - 18.4), (hx + 4.4, hy - 18.0),
                                  (hx + 5.0, hy - 25.2), (hx - 5.0, hy - 25.6)], 3),
              W.D["b_collar"], shade(COAT, 0.74), ink=ink(COAT))
