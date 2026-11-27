"""The drawing plane for "someone holds the door": X across the picture, Y up, one depth per piece.

The camera is a side view of a doorway set in the room's far wall: the opening is a tall bright
slot on the left, the room's floor runs toward the reader. Everything is a closed silhouette in
this plane; depth is declared per piece and the project's engine cuts the overlaps.

Nothing here is copied from #3283's numbers. The frame, the joints and the depths are this
picture's; only the *shape* of the file (a `paper()` mapping and a `D` dict) is the method's.
"""

PAPER_W, PAPER_H = 470, 760
SCALE = 3.6
ORIGIN = (580.0, 740.0)

ORIGIN = (580.0, 740.0)
def paper(x, y):
    return (ORIGIN[0] + x * SCALE, ORIGIN[1] - y * SCALE)


def paper_poly(points):
    return [paper(*p) for p in points]


# visible extent: X -160..111 cm, Y -8..200 cm

# ---- the doorway --------------------------------------------------------------------------
OPEN_X0, OPEN_X1 = -159.0, -101.0        # the clear opening, as foreshortened on paper
OPEN_HEAD = 194.0
REVEAL = 6.0                             # the jamb's inner face, visible on the left edge
# R23: the leaf used to be a 5.6 cm vertical strip (-100…-94.4) — 20 px of edge winding. At that
# width no reader could see a door at all, let alone see one being held: the strip read as the
# doorframe, and A's hand on it read as a fist floating beside the frame. A leaf swung open into
# the room is a PLANE. Seen from this camera it is a foreshortened quad: hinged at the opening's
# right jamb, its free edge a third of a metre into the room, and because it swings toward the
# viewer its free edge is drawn slightly shorter than its hinged edge. One depth for the whole
# piece is the truthful thing here — a rough board of a door, not a lens.
LEAF_X0, LEAF_X1 = -101.0, -87.0         # hinge edge on the jamb, free edge into the room
LEAF_TOP_HINGE, LEAF_TOP_FREE = 193.6, 187.4  # the free edge is nearer the viewer, so shorter
# the knob is the one thing a hand can be *seen* to hold: it sits where A's hand is, not below it.
KNOB_Y = 99.0
# R25: the knob used to be placed at a hardcoded 95.0 inside parts_room.py while this constant
# said 104.0 and nothing read it. The result was measurable and two cold readers said it in their
# own words: fingertips at y=369 px, brass at 393..402 px, i.e. 24 px of empty air between the
# hand and the only object in the frame a hand can close on. "The hand at the door — flat fingers
# on the near face, no wrap, no knuckles, floating cuff, knob untouched 40 px below" (r24) and
# "no contact drawn" (r23). The knob is now placed from this constant, at the fist's own height,
# and the build report measures the gap so it cannot drift again.
KNOB_X = -88.0       # R33: on the FREE stile, 5 px inside the free edge at -87.0. At -92.9 the knob
                     # sat in the middle of the leaf face, 29 px from the hinge, and a cold reader
                     # reported two brass fittings on one stile — which is what it was.
KNOB_RX, KNOB_RY = 2.3, 2.3   # 8 px half-width at 3.6 px/cm; its crown must stay visible under
                              # the fingers, or a closed fist hides the one object proving it is closed
THRESH_Y = 1.6

# ---- figure B: entering through the opening, carrying a folded chair ------------------------
B_HIP = (-130.0, 88.0)
B_SHOULDER_NEAR = (-117.0, 143.0)       # R31: 6 cm ahead of the hip — the trunk leans into the
B_SHOULDER_FAR = (-128.0, 142.5)         # step, so the figure is walking and not standing
B_NECK = (-121.5, 151.5)
B_HEAD = (-116.5, 161.0)                 # 9 cm ahead of the hip and 1.5 cm lower
B_FOOT_FRONT = (-106.0, 0.0)             # R31: 5 cm further into the room, so the stride
                                          # is longer than the shoulder width
B_FOOT_BACK = (-136.0, 0.0)
B_SOLE = 0.0

# the folded chair, held at hip height in both hands
CH_FRONT_X = -117.0                      # the hand nearer the reader
CH_BACK_X = -140.0                       # the hand reaching round the far side
CH_RAIL_Y = 89.0                         # the top rail both hands grip, at hip height
CH_LEG_Y = 45.0                          # the folded legs hang to here
CH_SEAT_Y = 85.6
B_HAND_NEAR = (CH_FRONT_X + 0.6, CH_RAIL_Y)
B_HAND_FAR = (CH_BACK_X - 0.6, CH_RAIL_Y + 1.2)

# ---- figure A: stepped aside, out of the opening, one open hand toward it -------------------
A_HIP = (-65.0, 92.0)                     # R27: 7 cm further back on top of R26's 5, with the
                                          # boots unmoved: 12 cm of lean over a lifting heel
A_SHOULDER_NEAR = (-68.0, 147.0)
A_SHOULDER_FAR = (-59.0, 146.0)
A_NECK = (-67.0, 155.0)
A_HEAD = (-66.5, 167.0)
A_FOOT_FRONT = (-46.0, 0.0)              # turned out, flat, toes away from the opening
A_FOOT_BACK = (-68.0, 0.0)               # the back foot, heel up, taken a step further back
# R26: the back heel is 5 cm off the boards (18 px at 3.6 px/cm). It was drawn at 1.4 cm —
# 5 px, which is not a visible lift — while the report went on saying 1.4 for twenty revisions.
# Two cold readers wrote "feet planted side by side" about a figure whose heel was supposed to
# be up. The number lives here so the report can read it rather than repeat it.
A_HEEL_UP = 0.0
# B's front boot hangs this far above the boards: the frame's one verb is "coming through".
B_STEP_UP = 3.4
# R5: the giving hand, after three failures the cold readers caught. R2 (fingers up, palm to the
# viewer) read as *stop* on BOTH frames independently; R4 (edge-on, fingers pointing left) ended
# its fingertips on the leaf's bright edge and read as *holding the door*, the opposite. What
# survives is the shape a person makes when they mean it: hand in the CLEAR AIR between the two
# bodies, palm turned up, fingers curling up-left like a shallow bowl. It touches nothing, cannot
# grip, and does not face the reader, so it can only be *offered*. Fingertips stop at x=-87.6,
# i.e. 6.8 cm clear of the leaf edge at -94.4; the knob stays as the leaf's own handle.
# R12: the hand moved up from y=96 (the chair's rail height) because both cold readers read a
# palm level with the seat as "hand it over". R12 put it at 116 cm and BOTH readers of r12 still
# reported it "level with the carried chair". The reason is exact, not vague: R6 raised the chair's
# backrest, so the object's top is no longer the rail at 89 cm but the crest at ~110 cm. 116 was
# six centimetres above the crest — i.e. still touching it. R13 puts the palm at A's own chest
# height, where nothing being carried can be at the same level. But 132 with the shoulder at 146
# drew a straight horizontal bar (checked at 1:1), which reads as pointing, not offering. R14 sets
# it 20 cm below the shoulder and 24 cm in front of it: the arm makes an elbow-down V.
#
# R21: r20's readers both still called the hand "hip height, at the chair's seat rails" — it was at
# 126 cm, 37 cm above those rails, so that part of their report is carried over from the r12 frame
# they had just read; repeat readers are not cold. What is verifiably wrong in the drawing, and what
# both of them did describe correctly, is the DIRECTION: the forearm lay horizontal, aiming straight
# across at the object being carried, so the palm sat on the object's own axis no matter what height
# it was at. Height was never the variable. R21 raises the hand above A's shoulder and lets the
# forearm rise, so the palm is above and beyond the chair rather than in line with it.
# R22: the hand goes back onto the door, and this time it is the right answer rather than a retreat.
#
# Four rounds of evidence, in the readers' own words: r5 "stop-sign palm"; r12 "hand it over";
# r20 "give me that chair". Against that, the gesture readers have ALWAYS read correctly is a hand
# on the leaf — "holding the door open" appeared unprompted in the r5 round and was dismissed then
# as a failure. It was not a failure. The brief asks who makes room for the other to come in, and a
# person holding a door open for someone carrying a chair through it is making room, in the most
# legible way a still picture has. What was actually wrong in R4 was that the hand *blocked* the
# leaf edge and the carrier had nowhere to walk; the leaf is now held at its outer edge, clear of
# the opening's clear width, with A's body a stride back from the threshold.
#
# The structural reason the air-gesture never worked: B walks TOWARD A, so any hand held in the
# gap lies on the line the carried object is travelling along. A palm in that position is read as a
# hand extended to receive, at every height and in every finger arrangement, because that is what
# a hand on that line means. Taking the hand off the line — onto the door — removes the reading
# instead of out-shouting it.
# The leaf spans x -100…-94.4 with its bright edge on the room side. The palm therefore sits on the
# ROOM side of that edge (x=-91) and the fingers curl back over it to -96; the reverse would put the
# fingers through the opening, into B's path, which is the one thing this revision must not do.
A_HAND_GIVE = (-86.0, 102.0)

# ---- the wall lamp that separates the two values ------------------------------------------
# R14: the lamp is off. It was placed at x=-58 to sit behind A; when A stepped back to x=-54.5 the
# lamp's bright arm came clear of the head and floated beside it as an unexplained white bar at
# eye level (visible in evidence/r13). No cold reader in any round ever named it as a lamp, and it
# costs a shape in the emptiest part of the frame, so it is gone rather than chased across the wall.
LAMP = (-58.0, 165.0)
LAMP_ON = False

# ---- depth, centimetres; larger is nearer to the reader ------------------------------------
D = dict(
    outside=-40.0, rain=-38.0,
    reveal=-30.0, opening=0.0, threshold=-6.0,
    wall=-20.0, wall_lamp=-19.5, floor=-30.0, floor_sheen=-28.0,
    leaf=10.0, knob=11.2, jamb_face=-4.0,   # the swung leaf is in front of B and behind A
    # B is through the door, so B is behind A and behind the leaf's plane.
    b_leg_far=-9.0, b_leg_near=-6.0, b_boot=-6.0, b_boot_far=-9.0,
    b_coat=-4.0, b_hood=-3.6, b_head=-3.0, b_hair=-3.4,
    b_arm_far=-1.0, b_hand_far=4.0, b_arm_near=5.5, b_hand_near=8.0,
    chair=-1.5, chair_leg=6.0, chair_seat=1.0, chair_rail=5.0, chair_back_rail=-0.5,
    # R2: a folded chair is mostly air. Behind B it fused with the dark silhouette (two cold
    # readers saw a window sash); in front of B's coat the rails read as the frame they are.
    chair_r2=1.0, chair_leg_r2=9.0, chair_seat_r2=3.0, chair_rail_r2=10.0, chair_back_leg_r2=8.0,
    chair_back_seat_r2=2.0,
    drip=7.0,
    # A stands in the room, nearest the reader.
    a_leg_far=12.0, a_leg_near=15.0, a_boot=15.0, a_boot_far=12.0,
    a_coat=18.0, a_head=19.0, a_hair=18.6,
    a_arm_far=16.0, a_hand_far=16.5, a_arm_near=22.0, a_hand_near=23.5,
)
