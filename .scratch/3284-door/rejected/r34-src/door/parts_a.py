"""Figure A: the person already in the room, stepped out of the opening and turned back toward it,
one hand open and lifted off the body in the direction of the door. Light coat against a dark
wall, so this figure's job is the opposite of B's: it has to be a light mass with a readable arm.
"""
import numpy as np

from . import swatch as P
from . import world as W
from .cel import blob, sharp, smooth, taper
from .figure import elbow, ink, shade, toward

COAT = P.COAT_A


# R13: A takes a real step back from the opening (9 cm), so that "giving way" is carried by the
# BODY and not only by a hand shape. Every number below that used to be pinned to the old hip at
# x=-62 is shifted by the same 9 cm; the hip, shoulders and head moved in world.py.
def boots(cel):
    # R34: both boots are FLAT and both point at the doorway. R26 had put a 5 cm heel-lift on the
    # far boot to stop "feet planted side by side"; three cold reads later the same lift was being
    # reported as "mid-step, not waiting" and as "her toe lifted" — a cue meant to say *stopped and
    # giving ground* that inverts into *walking away*. The real r30 fix was the stride back, not the
    # toe. Worse, both boots were drawn pointing RIGHT (into the room) while her head faces LEFT at
    # the opening: body and feet contradicted each other, which is the deepest reason "who gives way"
    # never settled. Toes now point at the door, soles rest on the boards, and each boot has a
    # contact shadow — reader-g measured that no shoe in r32 cast one.
    # toe LEFT (toward the opening), heel right under the ankle: the near leg lands at x=-47 and
    # the far one at x=-67, so these are pinned to those landings rather than eyeballed
    near = [(-57.4, 1.2), (-56.6, 4.4), (-52.8, 6.6), (-47.4, 7.2), (-45.2, 6.0), (-44.6, 2.6),
            (-45.4, -0.4), (-53.0, -0.6)]
    cel.piece("a-boot-near", smooth(near, 3), W.D["a_boot"], P.BOOT, ink=ink(P.BOOT))
    far = [(-77.4, 1.2), (-76.6, 4.4), (-72.8, 6.6), (-67.4, 7.2), (-65.2, 6.0), (-64.6, 2.6),
           (-65.4, -0.4), (-73.0, -0.6)]
    cel.piece("a-boot-far", smooth(far, 3), W.D["a_boot_far"], shade(P.BOOT, 0.85),
              ink=ink(P.BOOT))
    # the soles' lit edge: the toe faces the one light in the picture, and a lit underline is what
    # tells the eye the boot is standing on the boards rather than ending in them
    for nm, x0, xt, d in (("near", -53.0, -57.4, W.D["a_boot"]),
                          ("far", -73.0, -77.4, W.D["a_boot_far"])):
        cel.piece(f"a-sole-{nm}", sharp([(x0, -0.6), (xt, 1.2), (xt, 0.3), (x0, 0.3)]),
                  d + 0.3, shade(P.BOOT, 1.15), ink=None)
    # contact shadows, on the boards and directly under each sole: without them the boots are
    # pasted onto the floor rather than standing on it (reader-g, by value probe, r32)
    cel.flat("a-feet-shadow", [(-78.4, 0.0), (-44.0, 0.0), (-44.6, 1.4), (-77.8, 1.4)],
             W.D["floor_sheen"] + 2.2, shade(P.FLOOR, 0.55))


def legs(cel):
    hip = W.A_HIP
    far = [hip, (-61.0, 62.0), (-65.0, 30.0), (-67.0, 8.0)]
    near = [hip, (-55.0, 64.0), (-52.0, 30.0), (-47.0, 8.0)]
    cel.piece("a-leg-far", smooth(taper(far, [6.8, 6.0, 5.0, 4.2]), 3), W.D["a_leg_far"],
              shade(P.TROUSER, 0.86), ink=ink(P.TROUSER))
    cel.piece("a-leg-near", smooth(taper(near, [7.0, 6.2, 5.0, 4.2]), 3), W.D["a_leg_near"],
              P.TROUSER, ink=ink(P.TROUSER))
    cel.piece("a-cuff-near", [(-49.4, 29.6), (-46.4, 30.2), (-46.0, 27.6), (-49.2, 27.0)],
              W.D["a_leg_near"] + 0.3, shade(P.TROUSER, 1.2), ink=None)


def body(cel):
    hip = W.A_HIP
    coat = [(hip[0] + 8.2, hip[1] + 4.0), (hip[0] - 8.0, hip[1] + 4.0),
            (hip[0] - 4.0, hip[1] - 26.0), (hip[0] + 5.2, hip[1] - 27.0)]
    cel.piece("a-coat-skirt", smooth(coat, 3), W.D["a_coat"], shade(COAT, 0.97),
              shade=shade(COAT, 1.08), ink=ink(COAT))
    # R17: the shoulders were only 7.8 cm across while the hips were 14.6, so from the joint up
    # the coat pinched into a tube under a wide collar — the "assembled from loose pieces" look
    # reader-b named. A winter coat in profile is at least as deep at the shoulder as at the hip.
    # Careful with the sign: A_SHOULDER_NEAR is the MORE NEGATIVE x (the door side), so the left
    # edge of the polygon is near MINUS the margin and the right edge is far PLUS the margin.
    # R16 wrote those the other way round and the trunk inverted into a 1.4 cm sliver.
    trunk = [(hip[0] + 7.4, hip[1] + 3.0), (hip[0] - 7.2, hip[1] + 3.0),
             (W.A_SHOULDER_NEAR[0] - 2.6, W.A_SHOULDER_NEAR[1] - 1.0),
             (W.A_SHOULDER_FAR[0] + 2.6, W.A_SHOULDER_FAR[1] + 0.6)]
    cel.piece("a-coat-body", smooth(trunk, 3), W.D["a_coat"] + 0.3, COAT,
              shade=shade(COAT, 1.10), ink=ink(COAT))
    # the coat's front seam: one dark line down the chest, so the torso is not a single slab.
    # A pale bib panel (build G) read as a scarf lying across the chest, so it is a seam now.
    cel.piece("a-seam", sharp([(-54.4, W.A_HIP[1] + 2.0), (-53.6, W.A_HIP[1] + 2.0),
                               (-57.2, W.A_SHOULDER_NEAR[1] - 9.0),
                               (-58.0, W.A_SHOULDER_NEAR[1] - 9.0)]),
              W.D["a_coat"] + 0.6, shade(COAT, 0.72), ink=None)
    # the coat's skirt is the same cloth as the body: at 0.92 it read as a separate garment
    cel.piece("a-pocket", sharp([(-52.0, W.A_HIP[1] - 6.0), (-47.6, W.A_HIP[1] - 5.6),
                                 (-47.8, W.A_HIP[1] - 10.0), (-52.2, W.A_HIP[1] - 10.4)]),
              W.D["a_coat"] + 0.5, shade(COAT, 0.86), ink=ink(COAT))


def arms(cel):
    """One arm open toward the door, the other hanging. The open hand is the whole point of this
    figure: it is the only shape in the frame that points."""
    near_sh = W.A_SHOULDER_NEAR
    far_sh = W.A_SHOULDER_FAR
    give = W.A_HAND_GIVE
    # R15: with the hand out at chest height the old pole threw the elbow far to the right and the
    # 5.2 cm half-width fanned into a wing that filled the middle of the frame (seen at 3x). The
    # pole now sits under the shoulder and the sleeve is 20% narrower: a bent forearm, not a wing.
    # R18: at 4x the upper sleeve's ink edge crossed the chest as a hard dark curve, and with the
    # elbow under the shoulder the sleeve became a pennant laid over the coat — a second garment.
    # The elbow now swings forward of the body (pole x -7) so upper arm and forearm diverge, and
    # the sleeve is slimmer still.
    # R22: the hand is on the door's outer edge at 108 cm, so the arm is a shallow, almost straight
    # reach forward and slightly down from the shoulder — the pose of somebody holding a leaf open,
    # not presenting a palm. The pole sits just under the shoulder line so the sleeve stays a limb
    # and does not fan into the pennant that R18/R19 fought.
    el = elbow(near_sh, give, (near_sh[0] - 8.0, near_sh[1] - 16.0), 31.0, 27.0)
    # R8-R10: the far arm was the "pale wedge" both cold readers named as their weakest element
    # ("a bag, an arm held behind the back, or a coat tail"). Narrowing it (R8) and bending the
    # elbow inward (R9) each still left an octagon of a different value protruding past the
    # coat's edge — the fill, not the width, was what made it a separate object. It now hangs
    # straight down just INSIDE the coat's right edge in the coat's own shade, no ink, at a depth
    # behind the coat. Its only job is to say "the other arm hangs", so it must not have an
    # outline of its own.
    # R11: three revisions of narrowing/bending/recolouring the far arm (R8, R9, R10) each still
    # left a pale polygon poking out of the coat, because an arm seen from behind the body cannot
    # have its own silhouette at this scale — it can only be a second shape. So it is gone. In
    # profile the far arm is hidden by the near side of the body; a figure with one drawn arm is
    # the truthful drawing, and the near arm carries the whole gesture. The pale wedge both cold
    # readers called their weakest element no longer exists.
    hang = (far_sh[0] - 0.5, far_sh[1] - 50.0)
    el_h = elbow(far_sh, hang, (far_sh[0] + 4.0, far_sh[1] - 20.0), 31.0, 27.0)
    # R19: the sleeve and the coat were the same value, so the only thing that separated them was
    # the sleeve's ink outline — and that outline crossed the chest as a hard dark curve, like a
    # second garment laid over the first (4x, r17/r18). One cloth in two values needs no line: the
    # sleeve is now a shade darker than the coat and has no ink at all. It reads as the arm in
    # shadow, which is what it is.
    cel.piece("a-sleeve-near", smooth(taper([toward(near_sh, el, 0.35), el, toward(el, give, 0.85)],
                                            [3.6, 3.3, 2.9]), 3), W.D["a_arm_near"],
              shade(COAT, 0.90), ink=None)
    cel.piece("a-cuff-near", smooth(taper([toward(el, give, 0.80), toward(el, give, 0.94)],
                                          [4.3, 4.1]), 3), W.D["a_arm_near"] + 0.2,
              shade(COAT, 1.25), ink=None)
    # the open hand: a palm seen edge-on, fingers together and slightly spread, thumb up. It is
    # drawn large enough to read as *open* rather than as a fist: 9 cm from wrist to fingertip.
    gx, gy = give
    # R22: the hand is on the door. Three shapes were tried in the air between the bodies and all
    # three were read as asking for the chair, because a palm on the carrier's own line of travel
    # means "hand it here" at any height. A hand ON the leaf's outer edge, fingers curling round
    # it, means exactly one thing: this person is holding the door. It cannot be read as receiving
    # an object, and the leaf is a solid thing it can visibly close on.
    gx, gy = give
    # R23: the leaf is now a plane whose free edge runs vertically at x=-83, and the hand closes
    # on that edge from the room side: the palm/back of the hand is a slab just right of the edge,
    # and the fingers wrap LEFT over the edge onto the leaf's face, where they are seen against
    # the green and therefore read as fingers on a door rather than skin against a dark wall.
    # That is the whole difference between "fist near the frame" (r22) and "holding the door".
    cel.piece("a-hand", smooth([(gx + 4.4, gy - 2.4), (gx + 5.0, gy + 2.2),
                                (gx + 1.6, gy + 3.4), (gx - 1.6, gy + 2.4),
                                (gx - 2.0, gy - 1.0), (gx + 1.0, gy - 2.6)], 3),
              W.D["a_hand_near"], P.SKIN_A, ink=ink(P.SKIN_A))
    # the four fingers, wrapping over the free edge onto the leaf's face: each is a short taper
    # pointing left and slightly down, with air between them so the count reads at 1:1
    # R25: the four fingers used to run dead straight to x=gx-6.2 and STOP in front of dark green —
    # 24 px short of the knob, which sat at a hardcoded 95 cm below them. Both r23 and r24 readers
    # named the result: "flat fingers on the near face, no wrap, no knuckles". A finger that curls
    # down onto a knob ends LOWER than it starts, so each spine now runs out along the leaf and
    # then turns down over the knob's crown; the tips land on the brass (KNOB_Y), which is what
    # makes the hand a grip instead of a sign. They are drawn shallower than the palm but nearer
    # than the knob (11.2), so they visibly pass in FRONT of it.
    for i, dy in enumerate((1.9, 0.7, -0.5, -1.6)):
        tip_y = gy + dy - 2.4
        cel.piece(f"a-finger-{i}", smooth(taper([(gx - 1.4, gy + dy * 0.9),
                                                 (gx - 5.0, gy + dy - 0.2),
                                                 (gx - 6.4, tip_y)],
                                                [0.80, 0.70, 0.60]), 2),
                  W.D["a_hand_near"] + 0.15, shade(P.SKIN_A, 0.94), ink=ink(P.SKIN_A))
    # the knuckles: three short bumps on the hand's BACK, the same cue that makes B's chair grip
    # read as gripping rather than resting. They sit on the far edge of the palm, above the fingers.
    for i in range(3):
        kx = gx - 1.2 + i * 1.5
        cel.piece(f"a-knuckle-{i}", blob((kx, gy - 2.2), 0.62, 0.50, 10),
                  W.D["a_hand_near"] + 0.18, shade(P.SKIN_A, 1.16), ink=None)
    # the thumb hooks the other way, up the leaf's face on the near side of the grip: the one
    # part of the hand you can see from this angle that could not be extended to receive anything
    cel.piece("a-thumb", smooth([(gx + 0.6, gy + 1.6), (gx - 1.0, gy + 4.4),
                                 (gx + 1.8, gy + 4.0), (gx + 2.4, gy + 1.8)], 3),
              W.D["a_hand_near"] + 0.3, shade(P.SKIN_A, 1.10), ink=ink(P.SKIN_A))
    # R11: the hanging hand went with the far arm. Nothing lost — a hand behind the body would
    # also be a floating shape at this scale.
    return dict(give_elbow=el, give_hand=give)


def head(cel):
    hx, hy = W.A_HEAD
    # hair: one mass behind and above the skull, drawn first and behind it in depth
    cel.piece("a-hair", smooth([(hx - 3.6, hy + 7.0), (hx + 2.2, hy + 8.4), (hx + 6.2, hy + 4.0),
                                (hx + 6.8, hy - 2.0), (hx + 3.0, hy - 4.0), (hx + 1.0, hy + 2.0),
                                (hx - 3.0, hy + 3.0)], 3), W.D["a_hair"], P.HAIR_A,
              ink=ink(P.HAIR_A))
    # the head is turned back toward the door (to the reader's left), so the profile faces left
    cel.piece("a-face", smooth([(hx - 3.2, hy + 7.4), (hx + 2.6, hy + 6.4), (hx + 4.6, hy + 0.8),
                                (hx + 2.4, hy - 4.6), (hx - 1.8, hy - 5.8), (hx - 4.6, hy - 1.2),
                                (hx - 4.4, hy + 4.0)], 3), W.D["a_head"], P.SKIN_A,
              ink=ink(P.SKIN_A))
    cel.piece("a-nose", [(hx - 4.4, hy + 1.0), (hx - 6.2, hy - 1.4), (hx - 4.4, hy - 1.6),
                         (hx - 3.6, hy - 0.8)], W.D["a_head"] + 0.3, P.SKIN_A, ink=ink(P.SKIN_A))
    cel.piece("a-eye", [(hx - 3.2, hy + 1.2), (hx - 1.6, hy + 1.4), (hx - 1.4, hy + 0.4),
                        (hx - 3.2, hy + 0.2)], W.D["a_head"] + 0.6, ink(P.HAIR_A), ink=None)
    # R15: reader-b's weakest element was this junction: "head, pale collar lump and a detached
    # polygon below it do not line up; the neck is a gap … everything above the waist looks
    # assembled from loose pieces". The cause was arithmetic, not taste — the collar ended at
    # y=153 and the shoulders start at 146, so a 7 cm hole of background ran between them. A neck
    # piece at depth BEHIND the coat closes the hole; the collar then sits on it rather than
    # floating. Same construction as B's neck in parts_b.
    cel.piece("a-neck", smooth([(hx - 3.4, hy - 18.0), (hx + 2.6, hy - 18.0),
                                (hx + 2.6, hy - 5.0), (hx - 3.4, hy - 5.0)], 3),
              W.D["a_coat"] - 0.3, shade(COAT, 0.8), ink=None)
    cel.piece("a-collar", smooth([(hx - 4.0, hy - 5.0), (hx + 3.0, hy - 4.0),
                                  (hx + 6.0, hy - 12.0), (hx - 4.4, hy - 13.0)], 3),
              W.D["a_coat"] + 0.8, shade(COAT, 0.74), ink=ink(COAT))
