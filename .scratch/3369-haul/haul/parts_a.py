"""Figure A: the person up on the landing, taking the upper end of the mattress.

A is the frame's test of a *grip read from behind and above*. Three rounds of readers in the doorway
slice said the same thing about a hand placed near an object — "a hand in front of a brass plate",
"flat fingers, no wrap, no knuckles" — so the order here is fixed and not negotiable:

1. the slab's edge is drawn first (it is at depth 20, A is at 26–36, so A is behind it);
2. the palm sits on A's side of that edge and the slab's edge line passes **under** the knuckles;
3. four fingers curl over the edge and are seen *on* the slab, each with air between them;
4. the thumb comes down the slab's near face, because a hand carrying weight has its thumb on the
   load, not in the air;
5. the far hand shows only fingertips past the slab's far edge — the engine cuts the rest, and
   that is the only honest way to draw a hand behind a solid.

A's back is to the reader. A face cannot be read, so the stance has to carry the intent: weight
back on the rear foot, near foot up on the landing's nosing, shoulders turned slightly down the
flight toward the load.
"""
from . import parts_grip as G
from . import swatch as P
from . import world as W
from .cel import blob, sharp, smooth, taper
from .figure import elbow, ink, shade, toward

COAT = P.COAT_A


def boots(cel):
    x, y = W.A_FOOT_BACK
    cel.piece("a-boot-back", smooth([(x - 7.0, y + 2.2), (x + 3.4, y + 2.4),
                                     (x + 4.0, y - 1.0), (x - 6.6, y - 1.2)], 3),
              W.D["a_boot_far"], shade(P.BOOT, 0.9), ink=ink(P.BOOT))
    x, y = W.A_FOOT_FRONT
    cel.piece("a-boot-front", smooth([(x - 7.2, y + 2.4), (x + 4.2, y + 2.6),
                                      (x + 5.0, y - 0.8), (x - 6.8, y - 1.0)], 3),
              W.D["a_boot"], P.BOOT, ink=ink(P.BOOT))
    cel.piece("a-sole-front", sharp([(x - 7.2, y - 0.8), (x + 5.0, y - 0.6),
                                     (x + 5.0, y - 1.8), (x - 7.2, y - 2.0)]),
              W.D["a_boot"] + 0.3, shade(P.BOOT, 1.3), ink=None)


def legs(cel):
    hip = W.A_HIP
    back = W.A_FOOT_BACK
    front = W.A_FOOT_FRONT
    # R14: hip -> knee -> ankle, like B's. The knee is a joint, not an interpolation point: with the
    # foot planted and a load in the hands, the knee sits off the hip-foot chord or the legs are
    # tubes and the figure reads as standing.
    kf = W.A_KNEE_FRONT
    kb = W.A_KNEE_BACK
    far = [hip, kb, toward(kb, back, 0.35), (back[0] + 1.0, back[1] + 2.0)]
    near = [hip, kf, toward(kf, front, 0.35), (front[0] + 1.0, front[1] + 2.0)]
    cel.piece("a-leg-far", smooth(taper(far, [7.4, 6.4, 5.4, 4.6]), 3), W.D["a_leg_far"],
              shade(P.TROUSER_A, 0.9), ink=ink(P.TROUSER_A))
    cel.piece("a-leg-near", smooth(taper(near, [7.6, 6.6, 5.4, 4.6]), 3), W.D["a_leg"],
              P.TROUSER_A, ink=ink(P.TROUSER_A))


def body(cel):
    hip = W.A_HIP
    hem = [(hip[0] + 8.6, hip[1] - 26.0), (hip[0] - 8.4, hip[1] - 25.0),
           (hip[0] - 8.2, hip[1] + 2.0), (hip[0] + 8.4, hip[1] + 2.0)]
    cel.piece("a-coat-skirt", smooth(hem, 3), W.D["a_coat"] - 0.2, shade(COAT, 0.94),
              ink=ink(COAT))
    trunk = [(hip[0] + 7.8, hip[1] + 1.0), (hip[0] - 7.6, hip[1] + 1.0),
             (W.A_SHOULDER_BACK[0] - 1.0, W.A_SHOULDER_BACK[1] - 1.4),
             (W.A_SHOULDER_FRONT[0] + 2.2, W.A_SHOULDER_FRONT[1] + 0.4)]
    cel.piece("a-coat-body", smooth(trunk, 3), W.D["a_coat"], COAT,
              shade=shade(COAT, 1.10), ink=ink(COAT))
    # the belt: one horizontal on a long coat, and the datum that makes the lean visible
    cel.piece("a-belt", sharp([(hip[0] + 8.4, hip[1] + 2.2), (hip[0] - 8.2, hip[1] + 2.2),
                               (hip[0] - 8.0, hip[1] - 1.6), (hip[0] + 8.2, hip[1] - 1.6)]),
              W.D["a_coat"] + 0.4, shade(P.BOOT, 1.2), ink=None)
    # the coat's back seam, one line: a back has a spine, a slab does not
    cel.piece("a-seam", sharp([(hip[0] - 0.6, hip[1] - 22.0), (hip[0] + 0.2, hip[1] - 22.0),
                               (W.A_SHOULDER_BACK[0] + 2.4, W.A_SHOULDER_BACK[1] - 8.0),
                               (W.A_SHOULDER_BACK[0] + 1.6, W.A_SHOULDER_BACK[1] - 8.0)]),
              W.D["a_coat"] + 0.6, shade(COAT, 0.72), ink=None)


def arms_and_grip(cel):
    back, front = W.A_SHOULDER_BACK, W.A_SHOULDER_FRONT
    near_hand, far_hand = W.A_HAND_NEAR, W.A_HAND_FAR
    # R2: the near arm was built from the NEAR shoulder with its pole out to the +x side, which
    # threw a 60 cm cone of coat across the middle of the frame and read as a wing. A standing
    # figure whose near hand is across its body uses the shoulder on the other side of the trunk:
    # the upper arm crosses the back of the chest, the elbow sits low and beyond the coat's edge,
    # and the forearm rises to the load. So the near arm starts at the FAR shoulder.
    # R7: the arm was built from the FAR shoulder because that avoided a pennant when the hand
    # was across the body — but the hand is now near the near shoulder, and an arm from the far
    # shoulder crosses the chest as one wide slab (measured at 3x). With the hand this close, the
    # near shoulder is the correct root and the elbow tucks in under it.
    # R16: the hand is built first, in the slab's own frame, and the arm is solved to ITS wrist.
    # The hand used to be built from a hand point and the wrist then found by eye; that is how a
    # grip ends up beside a sleeve instead of on a slab.
    grip = G.hand(cel, "a", W.GRIP_U["a"], base=G.GRIP_DEPTH["a"], mirror=+1.0)
    wrist = grip["wrist"]
    el_near = elbow(front, wrist, (front[0] - 9.0, front[1] - 26.0), 32.0, 28.0)
    # the far arm hangs: A's lower hand is not on the load, and a second hand on a 183 cm slab
    # would say nothing the near one does not. R7: and it must not be DRAWN either. A is seen from
    # behind, so the far arm is hidden by the near side of the body; three builds drew it anyway
    # (no outline, coat's own shade, behind the trunk) and each time it appeared as a rounded lump
    # at the coat's edge. A hanging arm that cannot be seen is not drawn — the truthful figure has
    # one arm.
    hang_hand = (front[0] + 1.0, front[1] - 46.0)
    el_far = elbow(front, hang_hand, (front[0] + 8.0, front[1] - 20.0), 32.0, 28.0)
    # R6: the sleeve was 4.8 cm half-width at the shoulder tapering to 3.1 at the wrist, and with
    # the elbow high it fanned into a triangular pennant across the whole figure. A coat sleeve is
    # a tube: slimmer at both ends, widest at the elbow, which is a bend and not a flare.
    # R26: the sleeve STOPS SHORT of the wrist. `taper` adds a round cap 0.7 of the terminal width
    # past its last station (2 cm here), so ending the sleeve at the wrist point buried the whole hand
    # under its own cuff -- measured on v14 at 3x, only a 4 px sliver of skin survived. Ending at 0.90
    # of the elbow->wrist chord and narrowing the cuff to 2.5 cm leaves the hand's knuckles and the
    # whole supporting edge visible, which is the thing this round is about.
    cel.piece("a-arm-near", smooth(taper([toward(front, el_near, 0.42), el_near,
                                          toward(el_near, wrist, 0.90)],
                                         [3.9, 4.0, 2.5]), 3), W.D["a_arm"], COAT,
              ink=ink(COAT))
    # R16 (r6): the old hand was a palm slab with four strokes beside it and a thumb in the air.
    # Five rounds of cold readers read that as "laid on the edge", and they were right: no part of
    # it crossed the slab's contour. The grip is now hooks over the edge (parts_grip.py) and it is
    # built BEFORE the sleeve, because the sleeve is solved to the hand's wrist.
    # the far hand: four fingertips past the slab's far edge (NOT drawn: R1). At depth 18.5,
    # behind a load 63 px thick, only 3-4 px of each sliver cleared the far contour and they read
    # as four brown ticks attached to nothing. A is seen from behind; a hand that can only be read
    # as debris is not drawn. Her near hand is the grip a reader can follow to the slab.
    # the far hand: four fingertips past the slab's far edge, in the load's shade so they read as
    # shadow-side skin and not as a second object
    # R1: A's far fingertips are NOT drawn, the same rule B's far hand now follows. At depth 18.5,
    # behind a load that is now 63 px thick, only 3-4 px of each sliver cleared the far contour: in
    # the render they were four brown ticks floating above the pale edge, attached to nothing. A is
    # seen from behind and her far hand is behind the load; a grip that can only be read as debris
    # is not drawn. Her near hand is the grip, and it is the one a reader can follow to the slab.
    # (B's far grip point still fixes where the far fingers of that hand would be.)
    return dict(near=el_near, far=el_far)


def head(cel):
    hx, hy = W.A_HEAD
    # the hood, seen from behind: one rounded mass with the collar rising into it. No face at all,
    # because A is looking down the flight at the load and the reader is behind A's shoulder.
    cel.piece("a-hood", smooth([(hx - 6.6, hy - 2.0), (hx - 5.0, hy + 8.0), (hx + 2.6, hy + 9.6),
                                (hx + 7.4, hy + 3.0), (hx + 6.6, hy - 6.0), (hx - 0.4, hy - 8.6),
                                (hx - 5.8, hy - 6.2)], 3), W.D["a_hood"], P.HOOD_A,
              ink=ink(P.HOOD_A))
    cel.piece("a-hood-fold", smooth([(hx - 5.4, hy + 7.4), (hx - 2.0, hy + 9.0),
                                     (hx + 1.0, hy + 8.2), (hx - 2.6, hy + 6.4)], 3),
              W.D["a_hood"] + 0.3, shade(P.HOOD_A, 1.38), ink=None)
    # the neck BEHIND the coat: it closes the hood/collar hole and can never become a scarf
    cel.piece("a-neck", smooth([(hx - 3.2, hy - 20.0), (hx + 2.8, hy - 20.0),
                                (hx + 2.8, hy - 6.0), (hx - 3.2, hy - 6.0)], 3),
              W.D["a_neck"], shade(P.HOOD_A, 0.9), ink=None)
    cel.piece("a-collar", smooth([(hx - 5.0, hy - 6.0), (hx + 4.8, hy - 5.4),
                                  (hx + 6.4, hy - 13.4), (hx - 5.4, hy - 14.0)], 3),
              W.D["a_collar"], shade(COAT, 0.76), ink=ink(COAT))
