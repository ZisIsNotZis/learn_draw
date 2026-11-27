"""The drawing plane: profile coordinates, the paper mapping, and what depth means here.

This picture is drawn the way a hand draws a seated figure seen from her side-front: every form is
a closed silhouette in one plane. So the authoring space is that plane — `X` across the picture
(toward the reader's right; the figure faces `-X`), `Y` up from the floor — in centimetres, and the
paper mapping is one scale and one origin.

Depth is the one thing a plane cannot hold, so each piece declares it: a single number, larger
toward the reader. Depth *ordering* is therefore declared, but which piece cuts which is not — the
project's engine (`scripts/vector_visibility`) clips every piece against every nearer one, so a
piece drawn last but far away is still behind. The numbers are physical relations, not paint order:
the far leg is one thigh's breadth behind the near leg, the far arm is behind the trunk, the hair
hangs behind the head, the fringe falls in front of the brow.

Framing: 5 px/cm, origin at (700, 700) — the floor under the hip. The crown then sits 80 px below
the top edge and the floor line 100 px above the bottom; the machine's wheel leaves 200 px of floor
to the left. The figure and her work fill the frame.
"""
import numpy as np  # noqa: F401

# The frame is set by the subject: she and her machine span 104 cm across (wheel to back) and
# 124 cm up (floor to crown), so the paper is 900x800 at 5.4 px/cm and the drawing fills it
# corner to corner instead of floating in a letterbox.
PAPER_W, PAPER_H = 900, 800
SCALE = 5.4
ORIGIN = (640.0, 730.0)


def paper(x, y):
    """Profile (X, Y) in cm -> paper pixels (y down)."""
    return np.array([ORIGIN[0] + x * SCALE, ORIGIN[1] - y * SCALE])


def paper_poly(points):
    return [paper(*p) for p in points]


# ---- joints, centimetres above the floor --------------------------------------------------
SEAT_H = 45.0
HIP = (0.0, 47.0)
SHOULDER = (-9.0, 94.5)
NECK = (-10.5, 100.5)
HEAD_C = (-12.5, 112.5)
CROWN_Y = 124.0
KNEE = (-33.0, 50.5)
ANKLE = (-36.5, 8.5)
TOE = (-52.0, 3.4)
HEEL = (-29.0, 3.4)
# The far leg is turned out and its foot is up on the pedal. It is placed so that its knee and
# its shoe both stay clear of the near leg on paper; a far limb exactly behind a near one is not a
# second limb, it is a shadow, and the picture would claim two legs while showing one.
# The far leg is turned out and its foot rests on the machine's pedal. `ANKLE_FAR` is 11 cm to
# the left of `ANKLE` and 5 cm higher: measured on the render, less than about 8 cm of separation
# and the far shin disappears behind the near one, which leaves the picture claiming two legs and
# showing one.
KNEE_FAR = (-40.0, 49.5)
ANKLE_FAR = (-49.0, 13.5)
TOE_FAR = (-58.5, 9.2)
HEEL_FAR = (-45.0, 9.2)
# The two planes a foot can stand on, named once. The near sole is on the floor; the far sole is
# on the pedal's top surface. The shoe outlines and the acceptance report both read these, so a
# foot cannot float above its support while the report says it is on it (which is exactly what the
# first gate run caught: sole 8.2 against a pedal top at 9.9).
NEAR_SOLE = 0.0
PLATE_Y = 9.4
PEDAL_TOP = PLATE_Y + 0.5
FAR_SOLE = PEDAL_TOP

# ---- the machine --------------------------------------------------------------------------
# A domestic hand-crank machine. Its column and handwheel stand at the FAR end of the bed, where
# nothing of her body crosses them — at her end the wheel disappeared behind her forearms, and a
# wheel nobody can see does not say "sewing machine". The head, presser foot and needle are at the
# near end, under her hands.
BED_Y = 64.0                 # a hand below the seated elbow (95 - 31)
BED_X0, BED_X1 = -80.0, -46.0
HEAD_X0, HEAD_X1 = -55.0, -46.0
COL_X0, COL_X1 = -80.0, -74.4
WHEEL_C = (-79.2, 76.5)
WHEEL_R = 8.6
# ---- the action, as points ---------------------------------------------------------------
SPOOL = (-58.0, 66.4)            # the spool on the bed, where the thread starts
SPOOL_R = 2.0
# The machine's presser foot and its own needle stay where the cloth is fed; the needle she is
# threading is a separate, hand-held one (`needle_held`, in `D`).
NEEDLE_X = -49.5
# is where a person actually holds a needle up to look at it.
# Measured from the render of c54: with the hands at x -17 the forearm lay across the chest and
# the hand merged into the bodice. They now sit 12 cm further forward, clear of the body's outline,
# which is where anyone holds a needle they are looking at.
# The two hands are separated vertically as well as in depth, because two hands at the same height
# merge into one shape at this scale (build d3: the pair read as one mitten). The near hand grips
# the needle low; the far hand pinches the thread just above the eye.
HAND_NEEDLE = (-21.0, 79.0)      # the near hand, gripping the needle from below
HAND_THREAD = (-38.6, 90.4)      # the far hand, up and forward, holding the thread's end
NEEDLE_TOP = (-20.4, 88.4)       # the needle's point, up: 9 cm of steel above the grip
NEEDLE_EYE = (-20.8, 84.8)       # its eye, just above the fingers
THREAD_END = (-35.4, 87.6)       # where the far hand's fingers pinch the thread
THREAD_EYE_GAP = 14.8            # cm between the pinched end and the eye: the thread is *about to*
#                                  go through, and that gap is what a reader sees as the action
SPOOL = (-58.0, 66.4)            # the spool on the bed, where the thread starts
SPOOL_R = 2.0

# ---- depth, centimetres; larger is nearer -------------------------------------------------
D = dict(
    floor=-60.0, wall=-120.0, baseboard=-95.0,
    far_stool_leg=-12.0, stool_seat=-1.0, stool_near_leg=5.0, stool_mid_leg=1.5,
    far_thigh=-8.0, far_shin=-8.0, far_shoe=-8.0,
    hip=6.2, near_thigh=5.0, near_shin=5.0, near_shoe=5.0,
    # The apron's lap panel lies ON the thighs (near thigh 8.0), so its own depth must be greater
    # than the thigh's. At lap=7.0 the thighs cut it away and the lap vanished, which is the bug
    # the first cel build shipped: the panel was there and nothing of it was visible.
    # The lap tucks UNDER the apron skirt over the hip: physically the cloth at her back is the
    # nearest surface, so the hip's mass must be in front of the lap's panel. At lap=9.2 and
    # hip=-0.5 the lap's back end floated over the hip and the slab ended in mid-air (build c50).
    apron_back=-2.0, lap=7.4, hem=7.8, apron_fold=6.6,
    torso=-1.5, bib=6.5, collar=4.5, waist_seam=5.0,
    far_arm=-7.0, near_arm=10.0, far_hand=-5.0, near_hand=11.5,
    hair_back=-4.0, head=0.0, face=1.0, hair_front=2.6, bun=-6.0,
    # The action's objects, in front of the body: she holds the needle out where she can see it.
    # The thread is held out in front of her body, so it is nearer than the near sleeve that crosses
    # it on paper. At thread=13.0 against near_arm=10.0 the thread was in front, but at 12.0 it fell
    # behind and the sleeve cut it in two (build d7): the number is a physical relation, so it stays
    # clear of the arm.
    spool=-14.0, thread=15.5, needle_held=16.0,
    machine_stand=-24.0, machine_bed=-18.0, machine_arm=-15.0, wheel=-26.0,
    plate=-21.0, cloth=-16.0, needle=-14.0, machine_shadow=-30.0,
)
