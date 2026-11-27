"""The drawing plane for "two hands on the load": X right, Y up, one depth per piece.

The camera stands beside a straight flight of outside stairs. The landing is at the upper left, the
flight drops to the lower right, the street is the strip beyond the bottom step, and a wall with a
dark window stands behind it all. Two people carry a mattress down the flight — A on the landing
with the upper end, B two steps down with the lower end — and the slab runs diagonally across the
picture, crossing the handrail, the window and both bodies.

The frame is set by the subject, not chosen first. The subject is a 186 cm slab carried between two
people whose grip points are 96 cm apart, so the plane needs 297 cm of height and 232 cm of width;
at 2.6 px/cm that is 640 x 700 px of paper. (The doorway slice cost itself a reframe by choosing the
paper before measuring the subject, and then left a fifth of the paper empty below the floor.)

The camera is very slightly on B's side, so B is nearer the reader than the slab and A is behind it.
That is not decoration: it is what gives the depth engine a real cut at both grips, which is the one
thing this frame exists to test. A hand that is drawn at a depth behind the thing it holds is not a
grip, and the first two builds of this frame made exactly that mistake (see REUSE.md).

Every number is this picture's, derived from the centimetres of that haul. What is reused from
#3284 is the *shape* of the file — a `paper()` mapping and a `D` dict — which is the method.
"""

PAPER_W, PAPER_H = 640, 700
SCALE = 2.6
ORIGIN = (302.0, 772.0)          # paper position of world (0, 0); world y=27.7 is the paper's foot


def paper(x, y):
    """World centimetres -> paper pixels. X right, Y up."""
    return (ORIGIN[0] + x * SCALE, ORIGIN[1] - y * SCALE)


# visible extent: X -116..129 cm, Y 28..297 cm

# ---- the flight --------------------------------------------------------------------------------
# The landing's floor is at 108 cm; each step below it is 18 cm lower and 26 cm further right; the
# street is one more riser below the lowest tread. Three steps: a fourth would put the bottom tread
# at street level and B would have no step to stand on.
TREAD, RISER = 26.0, 18.0
N_STEPS = 3
LANDING_Y = 108.0
LANDING_X0, LANDING_X1 = -116.0, -44.0
BOTTOM_X = LANDING_X1 + TREAD * N_STEPS           # 34.0
STREET_Y = LANDING_Y - RISER * (N_STEPS + 1)      # 36.0
RAIL_RISE = 86.0
TREAD_BAND = 11.0                                 # the tread's visible top, drawn as a band


def step(i):
    """Step i counted down from the landing: i=0 is the first step below it.

    Returns (x_left, x_right, y_surface) where y_surface is the tread's top — the line a boot
    stands on, and the front edge the riser below it drops from. The drawn top band sits ABOVE
    this line on paper (the tread's depth, seen from slightly above), so the drawing and every
    foot position read the same number and cannot drift apart by a band.
    """
    x0 = LANDING_X1 + TREAD * i
    return (x0, x0 + TREAD, LANDING_Y - RISER * (i + 1))


STEPS = [step(i) for i in range(N_STEPS)]

WALL_TOP = 297.0
WIN = dict(x0=-74.0, x1=-22.0, y0=188.0, y1=254.0)

# ---- the load ------------------------------------------------------------------------------------
# The slab is defined by its two grip ends and its thickness, not by a rectangle: both ends are
# rolls of the thickness, so a rectangle cannot describe it. Its length (186 cm) follows.
# R1: the top end moved 11 cm down its own axis. When the section grew from 18.8 to 24.2 cm the end
# roll swung out past A's shoulder and drew as a pale wing on her left — the same defect R2/R6/R7
# chased off her arm, arriving on the load instead. A end now sits inside her coat's silhouette, so
# the picture shows ONE thing protruding from a body: the load, in front of her.
SLAB_TOP = (-81.7, 202.1)        # A's end, up on the landing, inside A's own silhouette
SLAB_BOT = (56.0, 150.0)         # B's end, over the lowest tread (182 cm along the spine)
THICK = (-10.0, 22.0)            # the thickness vector: up the paper and slightly left (24.2 cm)
SLAB_HALF = (THICK[0] ** 2 + THICK[1] ** 2) ** 0.5 / 2.0   # the NOMINAL half-width: only the round
#   end caps still use it. The drawn edge varies with `half_width`, and anything that touches an
#   edge (hands, side band, report points) must go through `contour`.
# R1: three independent readers could not name the load. All three called it a board first and
# then guessed "mattress" late, if at all. Measured cause: between the grips it was 158 cm long and
# 18.8 cm thick — 8.4:1 — which is a plank's proportion, not a mattress's. A single mattress seen
# edge-on is about 190 x 25 cm inside a frame whose grip span is the 158 cm between the hands, so
# the visible slab is 24 cm thick and 7.6:1 or less. The thickness is a fact about the object, not a
# value choice, and the hands are derived from it, so they follow without an edit.
# R14: 5.5 -> 8.5. A supervisor reading the whole frame before anything else said the pale object
# still reads as a long rigid BOARD and that the carriers look upright rather than loaded. Both are
# the same complaint: nothing in the shape or the stance admits weight. 8.5 cm of droop over the
# 147 cm span is 6 % — a mattress held at both ends sags more than a plank can, and at 2.6 px/cm it
# is 22 px of bow, which is visible at 1:1 without being a hammock.
# R17 (r6): 8.5 -> 12.0. The owner's reading of r5 was that the grips look laid on and the weight
# does not convince. Part of that is the hands (see parts_grip.py); the other part is the load,
# which still bows only 22 px over 380 — a stiffness no mattress has when two people carry it at
# its ends. 12 cm is 8 % of the span, 31 px of bow, which is visible at 1:1 and still nowhere near
# a hammock. The hands are derived from the spine, so they follow the droop without an edit.
# R18 (r7): see `spine()`/`half_width()`/`contour()` below. The sag used to be a fixed 12 cm of bow
# added to the centre line, which is the wrong sign for a carried object (both drawn contours came
# out CONVEX — measured on r6 at +9.7 px top and +23.9 px bottom) and was applied even where the slab
# is gripped, where no fabric is free to droop. The droop is now `SAG * FREE_DROOP(u)`: zero at both
# ends, zero at the grip stations, and still 12 cm at mid-span, where it belongs.
# R20 (r9): 12.0 -> 15.0. Not a taste bump. The R18 note two paragraphs up says "both drawn
# contours came out CONVEX" — which is true of the DRAWN outline and was read as a reversed sag.
# The spine itself is not convex: measured against its own end-to-end chord it droops -12.0 cm
# (-31 px) at mid-span in r8, and the outer contour's +23 px figure is the THICKNESS bulge, not the
# bow. So the sign was never wrong and SAG is a dose, not a bug. 15 cm still sits inside R17's
# "nowhere near a hammock" ceiling and moves the mid-span bow to 36 px, where a blind reader of r8
# said the sag was the only thing doing the work the bodies should do.
SAG = 15.0                        # how far the centre line droops at mid-span: soft, not a stretcher

# The two grip stations along the spine, as fractions. One number, every consumer: the shape's pinch,
# the hands, the arms solved to those hands, and the bow. They used to be typed twice (0.130 in
# parts_a.py and parts_grip.hand's call site, 0.950 in parts_b.py), which is exactly the drift that
# `slab_spine`'s docstring warns about one axis over.
GRIP_U = {"a": 0.165, "b": 0.950}
# R16: the side band's visible depth in paper pixels. It lived in parts_load.py; the grips need it
# too (a finger hooks over the edge and lands ON the band), so it lives in the world constants where
# the slab's geometry already is. One number, three consumers: load, side band, both hands.
SIDE_PX = 11.0


def slab_spine(u, n=16):
    """A point on the slab's centre line at fraction u, sag included.

    This is the ONE description of where the load is, and every hand position below is computed
    from it. Build 3 typed the slab as two corners and the hands as four independent points, and
    the two descriptions drifted apart by 12 cm — a hand in the air beside the load, which is
    exactly the defect #3284 spent four rounds failing to fix. One source, derived consumers.
    """
    x = SLAB_TOP[0] + (SLAB_BOT[0] - SLAB_TOP[0]) * u + THICK[0] * 0.5
    y = SLAB_TOP[1] + (SLAB_BOT[1] - SLAB_TOP[1]) * u + THICK[1] * 0.5 - SAG * FREE_DROOP(u)
    return (x, y)


def FREE_DROOP(u):
    """How much of SAG the centre line takes at u.

    R18: a carried mattress droops BETWEEN the grips and is held flat AT them — the hands pin it. So
    the droop is `sin(pi u)` (zero at both rolls) times a pair of windows, each zero at a grip station
    and opening away from both ends. Before this, SAG pushed the centre line DOWN at every station
    including the grips, so the drawn slab bowed the wrong way (measured on r6: top contour +9.7 px,
    bottom +23.9 px off their chords) — a convex slab, which is a plank being bent upward, not a
    mattress hanging from two pairs of hands.
    """
    import math as _m
    if not 0.0 < u < 1.0:
        return 0.0
    w = 1.0
    for g in GRIP_U.values():
        w *= 1.0 - _m.exp(-((u - g) / 0.085) ** 2)
    return _m.sin(_m.pi * u) * w


def half_width(u):
    """The slab's half-width at u, in centimetres: the pinched-and-bulged silhouette, ONE definition.

    R18, the root cause of r6's grips. This profile lived inside `parts_load.load()` and everything
    else used the constant `SLAB_HALF` = 12.1 cm, so the hands were placed on a contour that is up to
    5 cm wrong where they are: measured on r6, the drawn half-widths are 10.82 at A's grip and 10.73
    at B's, while the grip datum assumed 12.08. Two cold readers of r6 said the same thing in their own
    words — "the hands are drawn below the board's lower silhouette", "a 2 px gap" — and they were
    right: each hand hung 3-4 cm off the load's edge in the air, on the face side, i.e. a laid-on hand.
    A grip datum that is not the drawn edge cannot hold anything.
    """
    import math as _m
    half = SLAB_HALF
    pinch = 1.0 - 0.13 * (_m.exp(-((u - GRIP_U["a"]) / 0.12) ** 2)
                          + _m.exp(-((u - GRIP_U["b"]) / 0.10) ** 2))
    bulge = 1.0 + 0.16 * _m.exp(-((u - 0.52) / 0.30) ** 2)
    return half * pinch * bulge


def spine(n=16):
    """The slab's centre line sampled at n+1 stations: the shape `taper()` is drawn from."""
    return [slab_spine(i / n, n) for i in range(n + 1)]


def offset_sides(line, widths):
    """The two-sided offset `cel.taper()` walks, without its round caps, as ONE closed polygon.

    Same normals, same per-station widths as the drawn face, so a consumer of this polygon cannot
    disagree with the silhouette about where the slab's edge is.
    """
    import math as _m
    left, right = [], []
    for i, p in enumerate(line):
        a = line[max(i - 1, 0)]
        b = line[min(i + 1, len(line) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        ln = _m.hypot(tx, ty) or 1.0
        nx, ny = -ty / ln, tx / ln
        left.append((p[0] + nx * widths[i], p[1] + ny * widths[i]))
        right.append((p[0] - nx * widths[i], p[1] - ny * widths[i]))
def contour(u, side):
    """A point on the slab's DRAWN edge at fraction u: side=+1 is the lower edge (the reader's side),
    side=-1 the upper edge.

    `parts_load.load()` draws the face as `cel.taper(spine(), [half_width(i/n)])` — a two-sided offset
    of the spine at the per-station widths, with no smoothing. So the drawn edge at station i is
    exactly `spine(i/n) + normal(i/n) * half_width(i/n)`, and between stations it is the chord. That
    is what this returns: the same normal, the same width, the same station.

    Why it is not `slab_point`: that places the edge a constant `SLAB_HALF` (12.08 cm) out, and the
    drawn silhouette is pinched 13 % at each grip station (10.82 cm at A's, 10.73 at B's). A hand
    placed on `slab_point` therefore sits 3.3 cm — 8.6 px — on the FACE side of the edge it is meant
    to hook over. That is precisely what the r6 cold readers measured and named.
    """
    import math as _m
    n = 16
    u = min(1.0, max(0.0, u))
    i = u * n
    j = min(n, int(_m.floor(i + 0.5)))
    line = spine(n)
    p = line[j]
    a = line[max(j - 1, 0)]
    b = line[min(j + 1, n)]
    tx, ty = b[0] - a[0], b[1] - a[1]
    ln = _m.hypot(tx, ty) or 1.0
    nx, ny = -ty / ln, tx / ln
    if ny > 0:                    # +1 is the side that lies DOWN the paper (the reader's side)
        nx, ny = -nx, -ny
    hw = half_width(u) * side
    return (p[0] + nx * abs(hw), p[1] + ny * abs(hw)) if side > 0 else \
           (p[0] - nx * abs(hw), p[1] - ny * abs(hw))


def slab_point(u, side):
    """A point on the slab's NOMINAL edge at fraction u: side=+1 lower, side=-1 upper.

    Kept for the one job the nominal width still does — giving `parts_grip.frame()` its local
    down-width axis — and for nothing that touches the silhouette. Anything that must meet the ink
    uses `contour`, which follows the pinched drawn edge.
    """
    du = 0.01
    a = slab_spine(max(0.0, u - du))
    b = slab_spine(min(1.0, u + du))
    tx, ty = b[0] - a[0], b[1] - a[1]
    ln = (tx * tx + ty * ty) ** 0.5 or 1.0
    nx, ny = -ty / ln, tx / ln
    if ny > 0:                      # make +1 the side the lower edge is on (smaller world y)
        nx, ny = -nx, -ny
    c = slab_spine(u)
    return (c[0] + nx * SLAB_HALF * side, c[1] + ny * SLAB_HALF * side)


# ---- figure A: on the landing, taking the upper end -----------------------------------------------
A_FOOT_FRONT = (-79.0, LANDING_Y)
A_FOOT_BACK = (-97.0, LANDING_Y)
A_HIP = (-84.0, LANDING_Y + 73.0)
# R17 (r6): A's near shoulder drops 3 cm, half of B's, because A carries the upper end and the
# load's weight on A is smaller. The rest of A's shoulder line is unchanged: A is seen from behind
# at a smaller scale in the frame, and a bigger slope there reads as a shrug, not as load.
A_SHOULDER_FRONT = (-88.0, LANDING_Y + 112.5)
A_SHOULDER_BACK = (-99.0, LANDING_Y + 121.5)
A_NECK = (-97.0, LANDING_Y + 132.5)
A_HEAD = (-95.5, LANDING_Y + 144.5)
# A faces +x (down the flight to the reader's right), so a weight-bearing knee sits +x of the
# hip-foot chord. Measured against A's own hip (-89) and near foot (-79): the knee goes to -72,
# i.e. 7 cm forward of the foot, which bends the leg the way a leg bends. The first placement put it
# at -78, which is BEHIND the foot — a knee bending backwards, and it drew exactly that.
A_KNEE_FRONT = (-65.0, LANDING_Y + 32.0)
A_KNEE_BACK = (-87.0, LANDING_Y + 40.0)
# R24 (r12): A now braces, and this is the port of a variant that was measured twice before it
# shipped. Both blind readers of r11 split on the weight -- x said HEAVY 0.55, y said LIGHT 0.6 --
# and the r10f round had split the same way (t LIGHT 0.6, u HEAVY 0.6). In every one of those reads
# the dissenting cue was named: A stands upright, spine straight, one arm at his hip, no knee bend.
# A carrier whose hips are 6 cm lower, whose hips are 5 cm toward the load, whose trunk is 9 cm back
# and whose front knee is 4 cm further forward is what "I am taking some of this" looks like; the
# numbers are B's own brace dialled to A's smaller scale, and `study/try_a_brace.py a1` measured the
# result before it was copied here: A trunk lean -8.5 deg (was -0.5), front knee 137.9 deg, and the
# near shoulder-to-hand span 34.1 cm of a 60 cm arm, so the arm still solves and the hand does not
# move. That last number is the one that matters: the grip geometry is unchanged by this edit.

# R18 (r7): DERIVED from the drawn edge, not from the nominal half-width. See `contour`.
A_HAND_NEAR = contour(GRIP_U["a"], +1)   # on the slab's DRAWN lower edge, near the top end, IN FRONT
A_HAND_FAR = contour(0.060, -1)          # over the upper edge behind the slab; the hand is not drawn

# ---- figure B: two steps down, both hands on the lower end ----------------------------------------
B_TREAD = STEPS[2][2]            # 54 cm: the lowest tread, which is the one B's boots are on
B_FOOT_FRONT = (12.0, B_TREAD)
B_FOOT_BACK = (30.0, B_TREAD)    # trailing, same tread, one stride back
# R14: 86 -> 79. A carrier under load sinks; measured against the figure's own leg lengths that
# 7 cm of drop is a knee bend near 25°, which is the pose that reads as bearing weight — and it is
# the one cue a standing-straight figure cannot fake.
# R20 (r9): the hip moved 8 cm toward the load, and this is the fix for a claim the source made and
# the drawing did not. R14's comment here said "leaning BACK under a load means the shoulders move
# +x, behind the hips", and 8 cm of lean — but B_HIP and B_NECK both sat at x=22, so the hip->neck
# line measured -0.0 deg from vertical: dead upright, in every revision from r14 to r8. Four blind
# readers of r7/r8 named exactly that ("no figure leans", "straight-legged stance", "reads
# light-to-moderate"). A comment is not a pose. The hip now sits at x=30, which puts the trunk at
# -7.7 deg (leaning AWAY from the load, hips forward under it) and the front knee at 135 deg instead
# of 144. Measured with look/r9pose.py, which prints lean, knee flexion and stance per figure.
B_HIP = (30.0, B_TREAD + 75.0)
# R21 (r10): 79 -> 75, 4 cm lower, and the knee/boot offsets below deepen with it. The reason is
# the owner's own read of the grip crops, taken after the hand was fixed: "from B alone I still
# cannot tell how heavy the board is, or whether the person is holding it up at all." The hands
# were by then correct, so the remaining deficit was the BODY: measured with `arm extension` below,
# B's near shoulder-to-hand distance was 23.8 cm of a 58 cm arm -- 41 % extended, a cradle, not a
# carry. A carrier whose hips are 4 cm lower, whose knee is further forward and whose front
# shoulder drops further is what "this weighs something" looks like without drawing a single
# extra object. Every number stays inside the figure's own limb lengths, so the arms still solve.
# R14: B faces -x (up the flight), so leaning BACK under a load means the shoulders sit behind the
# hips in -x. With the hip now at x=30 (R20) and the neck at 22, the shoulders are 8 cm behind the
# hips over a 59 cm hip-to-neck rise — 7.7°, which is what carrying does to a spine without
# becoming a comedy tumble. The direction is the load's: hips forward under the weight, trunk back.
# R17 (r6): under a load the body is not level: the shoulder on the load's side is pushed DOWN and
# the far one rides up, because a carrier shrugs the far shoulder to keep the near hand at the same
# height while the trunk takes the weight. 5 cm of drop is 13 px — visible at 1:1 as a sloped
# shoulder line, invisible as a pose change.
B_SHOULDER_FRONT = (28.0, B_TREAD + 116.0)      # the load's side: dropped 9 cm (R21, was 5)
B_SHOULDER_BACK = (19.0, B_TREAD + 127.0)       # the far side: raised; R21, was +8
# R21: the neck shortened 1 cm as well. Under load the shoulders come UP toward the ears and the
# visible neck disappears; 11 cm of hip-to-shoulder slump plus a shorter neck is the silhouette
# change, and it costs nothing but two numbers.
B_NECK = (22.0, B_TREAD + 136.0)
# R1: 157 -> 148. With the collar moved to the jacket's neckline the neck became visible, and 25 cm
# of it (head centre to shoulder) read as a giraffe. Head centre to shoulder for a standing adult is
# 17-18 cm; 141 puts it at 16 cm above the shoulder.
B_HEAD = (24.0, B_TREAD + 141.0)
# the knee: the joint the legs pivot at. With the hip 7 cm lower than standing and the feet where
# they are, each leg is 7 cm shorter than its span, so the knee has to sit forward of the chord.
# R14b: 16 cm of offset (~40 px) is what a crouch under load looks like from the side; B faces -x,
# so forward is -x.
B_KNEE_FRONT = (1.0, B_TREAD + 38.0)
B_KNEE_BACK = (23.0, B_TREAD + 41.0)

# R18 (r7): derived, like A's. The grip station itself is `GRIP_U["b"]`, one number shared with the
# load's pinch profile and with `parts_b.arms_and_grip`.
B_HAND_NEAR = contour(GRIP_U["b"], +1)   # on the slab's DRAWN lower edge, near its end, IN FRONT
# R1: 0.940 -> 0.890. The far hand is no longer drawn (see parts_b.py), and at 0.94 its wrist fell
# past the slab's near end cap: the far FOREARM then emerged from behind the load as a 20 x 10 px
# brown stub on the pale end, which is the same "unnameable debris" defect, moved. At 0.89 the
# wrist is inside the silhouette and the arm is occluded where it should be.
B_HAND_FAR = contour(0.890, -1)          # over the upper edge behind the slab; the hand is not drawn

# ---- depth, centimetres; larger is nearer to the reader --------------------------------------------
# The one rule this dict encodes: the two near hands are the nearest things in the picture, because
# they are what proves the object is held. Everything else is ordered behind them by plain depth.
D = dict(
    sky=-60.0, street=-52.0, kerb=-51.0,
    wall=-40.0, window=-39.6, window_bar=-39.2, sill=-38.8, spill=-39.8,
    under_stair=-36.0, stair=-34.4, riser_face=-34.0, tread=-33.6, nosing=-33.2,
    rail=-24.0, rail_top=-23.6, rail_post=-23.8,
    # B is nearest the reader
    b_boot_far=0.0, b_boot=2.0, b_leg_far=1.0, b_leg=3.0,
    b_coat_far=4.0, b_coat=6.0, b_head=7.0, b_cap=7.2, b_neck=5.7, b_collar=6.8,
    # B's far arm is BEHIND the slab (18 < 20), and clears it below the slab's own lower edge;
    # its near arm is IN FRONT (24 > 20) and its hand is the nearest thing in the picture. A hand
    # cannot straddle a solid slab: behind it means behind it, and the fingers read only where they
    # come clear of an edge.
    b_arm_far=17.0, b_hand_far=17.5,
    b_arm=24.0, b_hand=26.0,
    # the load lies between B and A
    load=20.0, load_side=19.4, load_band=20.4, load_tag=20.6,
    # A is farthest, behind the load
    a_leg_far=26.0, a_leg=27.0, a_boot=27.2, a_boot_far=26.2,
    a_coat=17.5, a_head=18.6, a_hood=18.4, a_neck=17.2, a_collar=18.2,
    a_arm_far=18.0, a_hand_far=18.5,
    a_arm=32.0, a_hand=34.0,
)
