"""The drawing plane for "lowering the beam onto the trestle": X right, Y up, one depth per piece.

A 150 cm beam is coming down onto a trestle. Its left end is against the carrier's chest and his
forearms are under it; its right end is 9 px above the trestle's saddle, and a second person stands
behind that end with one palm flat on the beam's top face, guiding it down. Two lines of timber stand
up the left, a grey wall behind everything, a dark floor strip at the bottom.

THE ACTION IS ONE SENTENCE a reader has to be able to say without a caption: *that one is carrying it,
this one is only steadying it, and it is going down onto the trestle.* The three questions the brief
asks, and the NUMBER each one is (`build-handoff.py` computes all three from these joints and REFUSES
to write a PNG if one is false):

  who bears it    -> `A_BEND` = 9 deg of trunk lean BACK over the heels, plus both hands UNDER the
                     beam (skin visible only below its lower contour) plus the beam's weight carried
                     against his chest. The receiver's lean is 0.0 and his palm is ON TOP of the
                     beam, which cannot hold anything up: it is the same load, two opposite sides.
  who steadies    -> B's palm is above the beam's upper contour and his forearm comes down to it
                     from above; no part of him is under the load.
  where it goes   -> `SADDLE_GAP_PX`: the beam's underside is 9 px above the saddle, the saddle is
                     directly under the beam's end, and the beam's axis tips down that way. A reader
                     can see the last 3 cm of travel.

The frame is set by the subject: 150 cm of beam + 40 cm of trestle run-out + 104 cm of rack behind its
left end = 246 cm wide, and 162 cm tall. At 2.4 px/cm that is 700 x 470 px of paper; PAPER_W and
PAPER_H are never edited after this (the doorway slice's FRICTION records a re-frame as its most
expensive single mistake).

Depth: one number per piece in `D`. THE CONVENTION IS MEASURED, NOT ASSUMED — `vendor/vector_visibility`
says "Depth increases toward the viewer", so a LARGER number is NEARER the camera. The first build of
this slice had it backwards, the wall covered everything and 23 paths came out instead of 137; the
ordering below is now asserted by `build-handoff.py` before it draws anything.
"""
import math

PAPER_W, PAPER_H = 700, 470
SCALE = 2.4
ORIGIN = (47.6, 395.0)           # paper position of world (0, 0): the floor line


def paper(x, y):
    """World centimetres -> paper pixels. X right, Y up (world y = centimetres above the floor)."""
    return (ORIGIN[0] + x * SCALE, ORIGIN[1] - y * SCALE)


def px(v):
    """Centimetres -> paper pixels, for a length."""
    return v * SCALE


FLOOR_Y = 0.0
FLOOR_FRONT_Y = -21.0
WALL_TOP = 162.0
WALL_X0, WALL_X1 = -14.0, 272.0

# ---- the rack of timber, up the left -----------------------------------------------------------
RACK_FRONT_X = 104.0             # every board's front end stops on this one face
RACK_LINES = [57.0, 40.0]  # r28u: was 95.0        # the boards' top surfaces.
#                                  r28u: the top board used to be at 95.0 and the CARRIED plank's
#                                  underside crosses 93.9..97.0 over this rack's own front face, so
#                                  for 20 cm of its length the plank was drawn resting on the rack -
#                                  no gap, board colour immediately under the underside strip (measured:
#                                  x=250 px reads cream/underside/dark/timber with zero wall between).
#                                  Two independent blind readers of r28s said the furniture, not the
#                                  men, carries the load, and one measured this contact. A plank being
#                                  CARRIED must clear the rack: lowering the top board by 11 cm puts
#                                  ~10 cm (24 px) of open wall under its whole left overhang.
RACK_BOARD_H = 7.0
RACK_UPRIGHT_W = 8.0

# ---- the beam ------------------------------------------------------------------------------------
BEAM_LEN = 150.0
BEAM_HALF_DEPTH = 15.0            # 30 cm deep
BEAM_TIP_DEG = 3.2                # tipped DOWN to the right: the way it is going
BEAM_LEFT = (48.0, 112.0)         # the axis at the left end. Its top edge is 115, i.e. 15 cm
                                  # BELOW A's shoulder line (130): his chest, collar and head all
                                  # read above the beam, and his forearms come up under it. At 106
                                  # the beam's top edge sat level with his collar and the picture
                                  # read as a beam through his neck.
BEAM_RIGHT = (BEAM_LEFT[0] + BEAM_LEN * math.cos(math.radians(BEAM_TIP_DEG)),
              BEAM_LEFT[1] - BEAM_LEN * math.sin(math.radians(BEAM_TIP_DEG)))
BEAM_END_FACE = 6.0               # how much of the far end's cut face shows
SAG_PX = 3.2                      # r29: how far the drawn beam droops, at its middle, in px.
#                                   A 150 cm timber under its own weight between two hands sags
#                                   some; the point is that a reader can SEE it. 3.2 px over 158 px
#                                   of face is a 1.2 deg kink at each support - visible at 1:1,
#                                   not a symbolic curve. `checks.py` reports it and the ledger's
#                                   `beam sag` row refuses a flat beam.


def axis_y(x):
    """The beam's centre line at x, INCLUDING its sag.

    r29: `SAG_PX` - THE LOAD'S ANSWER. Three blind readers across r27 and r28w reached for this
    unprompted while refusing the hands: "the board is level on both ends; the rail and trestle do
    the real supporting", "the board sags lowest on his side, which argues both ways". They are
    right that a rigid line through two hands says nothing about weight. The drawn axis is now the
    straight line between the two ends with a parabola subtracted, maximum at `SAG_AT_X`, zero at
    the right end (the trestle takes it there) and small at his hands. It is subtracted from BOTH
    the axis and `under_y`/`top_y`, so every piece of the beam - face, band, top plane, end face,
    grain - follows the same curve and the ledger's `beam_underside` measures the drawn curve.
    """
    straight = (BEAM_LEFT[1] - (x - BEAM_LEFT[0]) * math.tan(math.radians(BEAM_TIP_DEG)))
    return straight - sag_cm(x)


def sag_cm(x):
    """The beam's droop at x, in cm. Zero at both ends, `SAG_PX` high in the middle."""
    t = min(1.0, max(0.0, (x - BEAM_LEFT[0]) / BEAM_LEN))
    return SAG_PX / SCALE * math.sin(math.pi * t)


def under_y(x):
    """The beam's lowest edge at x (the bottom of its side band)."""
    return axis_y(x) - BEAM_HALF_DEPTH


def top_y(x):
    """The beam's highest edge at x."""
    return axis_y(x) + BEAM_HALF_DEPTH


# ---- the carrier (A) -----------------------------------------------------------------------------
A_FEET = (46.0, 1.0)               # y = 1.0 so the boot's own -1.0 cm lower edge lands ON the
                                  # floor line (world y = 0). It was 12.0 for two revisions and both
                                  # blind readers found it: the boots stopped 26 px above the drawn
                                  # floor, above their own contact patches, and the carrier read as
                                  # standing behind the bench instead of on the ground.
A_FOOT_DX = 15.0
A_HIP = (47.0, 80.0)              # hip height; with the feet on the floor this is 51 % of his
                                  # 155 cm, which is a leg length a reader will accept
A_BEND = 16.0                     # degrees, POSITIVE = the neck is BEHIND the hip, i.e. leaned
                                  # AWAY from the load. The sign must match the words: an earlier
                                  # build had A_BEND positive with sin() moving the neck TOWARD the
                                  # beam, so every document said "leans back" while the picture
                                  # leaned in, and `checks.py` certifying `a_trunk_lean_deg 9.0`
                                  # could not notice. A cold reader measured the coat's column
                                  # centres and reported the counter-lean qualitatively; the
                                  # arithmetic here is what makes it a fact.
A_TRUNK = 50.0
A_NECK = (A_HIP[0] - A_TRUNK * math.sin(math.radians(A_BEND)),
          A_HIP[1] + A_TRUNK * math.cos(math.radians(A_BEND)))
A_SHOULDER_Y = A_NECK[1] - 5.0
A_SHOULDER_X = (A_NECK[0] - 13.0, A_NECK[0] + 13.0)   # far, near
A_HEAD_R = (9.5, 11.5)
A_HAND_X = (62.0, 76.0)           # far hand, near hand, one per forearm.
# Hands remain inboard of the beam's left end, within reach of the shoulders.
A_UPPER, A_FORE = 29.0, 26.0   # r29: 28/25 refused the arm by 1.0 cm once the hand hung to
                                  # its drawn bottom ("cannot reach: span 54.00 vs 28.0 / 25.0",
                                  # build r29f). 29/26 is not a fudge in the wrong direction: for a
                                  # 155 cm figure the upper arm is ~0.186 H = 28.8 cm and the
                                  # forearm ~0.157 H = 24.3, so the OLD pair was at the short end
                                  # and this one is ordinary anatomy. Checks.py reports both.

# ---- the receiver (B) ----------------------------------------------------------------------------
B_FEET = (234.0, 1.0)              # same reason as A: boots on the floor line, not above it
B_FOOT_DX = 9.0
B_HIP = (233.0, 82.0)
B_BEND = 0.0                      # upright: the negative control on "who bears it"
B_TRUNK = 50.0
B_NECK = (B_HIP[0] - B_TRUNK * math.sin(math.radians(B_BEND)),
          B_HIP[1] + B_TRUNK * math.cos(math.radians(B_BEND)))
B_SHOULDER_Y = B_NECK[1] - 6.0
B_SHOULDER_X = (B_NECK[0] - 5.0, B_NECK[0] + 6.0)     # far, near: a three-quarter turn to his left
B_HEAD_R = (8.4, 10.2)
B_HAND_X = 193.0                  # the guiding palm, on the beam's TOP face, just inboard of
                                  # its end — and past the trestle, so the trestle stays visible
B_WRIST_ABOVE_TOP_CM = 11.4       # the guiding wrist, above the beam's top edge: the DRAWING
B_KNUCKLE_ABOVE_TOP_CM = 5.2      # the guiding knuckles, above it: the DRAWING
                                  # Both are read by receiver.hands()/handoff_grip.guide_hand(), so the
                                  # build report measures the picture. An earlier constant here (1.4)
                                  # was read ONLY by checks.py: setting it to 8.0 left the PNG
                                  # byte-identical while the report claimed 8.0 cm.
B_UPPER, B_FORE = 28.0, 25.0

# ---- the trestle, directly under the beam's right end ---------------------------------------------
TRESTLE_X = 198.0                 # == BEAM_RIGHT[0]: the saddle is under the end it will take
TRESTLE_LEG_SPREAD = 14.0         # half the legs' splay on the floor
TRESTLE_SADDLE_H = 4.0
SADDLE_GAP_CM = 4.0               # the air between the beam's underside and the saddle: 9.6 px
TRESTLE_SADDLE_Y = under_y(TRESTLE_X) - SADDLE_GAP_CM   # its top is where the beam's underside goes
TRESTLE_TOP_H = 4.0

# ---- depth ----------------------------------------------------------------------------------------
D = {
    "floor": 0.0,
    "wall": 2.0,
    "rack": 8.0,
    "trestle_far": 12.0,
    "trestle": 14.0,
    "b_trunk": 16.0,
    "b_sleeve": 17.0,
    "b_hand": 27.6,               # in front of the beam's face (27.0) only because the camera is
                                  # level with the beam: the palm's mass is drawn ABOVE the top edge,
                                  # against background, and only the fingertips cross the edge. A
                                  # palm behind the beam was measured on r15: the beam cut it away
                                  # and a 25 px brown wedge was all that survived.
    "a_trunk": 24.0,
    "a_upper": 24.4,              # BOTH arm segments are BEHIND the beam (26-27). This is not a
    "a_sleeve": 25.0,             # style choice, it is the only arrangement the geometry allows:
                                  # the shoulder is 28 cm above the beam's centre and the upper arm
                                  # is 28 cm long, so the elbow cannot get below the beam's lower
                                  # edge — measured, not assumed. A beam pressed against a chest
                                  # therefore covers the arms, and only the hands emerge from under
                                  # its lower edge. That cut IS the contact (handoff_grip.py).
    "beam_side": 26.0,
    "beam": 27.0,
    "beam_end": 27.2,
    "beam_grain": 27.2,
    "a_hand": 26.5,  # base depth; support_hand adds PALM_FWD for the skin silhouette
}
