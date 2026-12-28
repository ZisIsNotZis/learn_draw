# Carry the turn through the wrist · 28 December

[Pen](../2026-12-28-pen/README.md) made the outline legible but left
a detached-looking hand. Return supplies the same geometry and the
unmodified ink for this pair. Can a continuous turn into the palm make
the hanging hand and grip clear in the whole drawing? Require an
unprompted read of that action. Do not promote on smoothness.

## Mechanical comparison

Keep the cuff, elbow, loaded heel, index base, index bend and train.
Ease the distal third of the forearm into the wrist. Sweep from that
section to the knuckles on quadratic rails. Rotate the transverse arch
about the index toward the wrist angle so the palm opens before the
fingers curl. Attach the thumb to the actual web. Guide both banks
out of that web and across the chord from heel to index. The original
thumb inverted when retained on the new palm. The first curved thumb
still inverted in two hip offsets. A terminal section perpendicular
to the chord corrected that reversal.

Pen's old measurement ended at the first intermediate palm row. The
row now lies closer to the wrist. To compare the two shapes fairly,
bend.py follows the same projected arc length both ways from each
wrist. One span is the distance across the shared rail. Also inspect
every successive segment from six intervals above the joint through
the palm, both outside contours and the junction with the little finger.
These are projected directions, not anatomical joint angles.

|Absolute turn in degrees, 27 poses|Return|Carpus|
|---|---:|---:|
|Half span on each side|71.65–83.55|26.61–36.15|
|One span on each side|64.64–76.83|46.60–58.26|
|Largest axis step|77.25–88.45|19.75–27.84|
|Largest outer contour step|78.69–90.97|19.48–28.01|
|Largest inner step through thumb|50.66–62.03|12.29–15.37|
|Palm to little finger|1.17–6.15|22.39–29.79|

The little finger takes more of the bend. The effect is smaller at a
whole span, as expected with both contacts fixed. A smoother wrist
does not establish a better silhouette or prove force.

## Reproduction

Run `bash docs/evidence/2026-12-28-carpus/replay.sh .tmp/new-carpus`
from root with an unused destination. Run bend.py and compare.py on
[Return](../2026-12-28-return/README.md) with the staged plate's
.scratch/35-r1-articulated-study/evidence/A-full-figure-v2 directory
and plate root on PYTHONPATH in that order. Compare to before.txt
and fixed.txt. compare.py fingerprints the arm chain, first fourteen
rails, wrist, index base and full train on three responses by nine
hip placements. Both versions match in all 27 cases. sweep.py tests
both triangle diagonals of the near arm and hand, contact knot and
transverse crossings in the same cases. The inherited tests check
depth gaps, displaced cuffs, finger clearance and visibility separately.

## Whole image

|ID|source|edge F1 / distance|native SHA-256|
|---|---|---|---|
|93|Return reused|.434 / 27.4|723af4a255c7c59284b60772702e3a58547f94ed1077cf32852968263ee74326|
|57|Carpus|.432 / 27.4|31281f6e5951b10fb62aa51458fc38f6281ae137ac084d4cb34558e19639b927|

11 tests in 191.684 seconds. Two builds without teacher and two check
images agreed. The palm, thumb and three free fingers retain their
uncovered areas across nine hip offsets. Index retains 45–47%.
Removing the palm exposes 322–382 square units of cloth. The new check
differs at 2432 native pixels within x765–882, y772–915. Report windows
at (896,960), (960,640), (704,256) do not cover that change.

The independent native reader saw a seated or floating witch, a tired
or uncertain downward look, hidden far arm, unclear support and a
detached-looking hanging hand. No spontaneous grip. This contradicts
the prediction that the sharp wrist corner alone was responsible.

A saw 57 first, B 93 first. Both confirmed the seated figure at
right, pink shard, 127/204/191 and x717 at both tolerances. They
saw navy, blue, teal, cream, pink, lavender and aqua. Both inferred
a central hand, failed the panel and hand crossing, and missed the
expression. A called the outside arm a phantom limb, preferring the
compact 93. B saw a frontal upright figure, preferring 57 slightly
for finger separation. The hand attribution at (660,670) contradicts
the visible upper shirt. At (680,690) is the near panel and at
(680,720) the belt. In 57 the arm occupies x791–823 at row 825,
the palm x802–827 at 850, and the fourth digit runs from 880 to
897. No extra limb was created. Retain the perceptual failures.

Run scripts/portrait_scores.py with checklists.txt on stdin.
Both **4 / 4.5 / 5 / 2.5 / 4 / 1.5**. No contested axis. No promotion.

## The reference does not require a displayed fan

Run edge.py with image.jpg, 93 and 57 native images. At rows
870/880/890/900 the teacher's uninterrupted pale interval tapers
from 21 to 15 to 10 to 3 samples. At 890 the drafts have three
and four separate runs. These are colour observations. They cannot
locate a hidden fingertip or determine the grip. They corroborate
[Selvedge](../2026-12-24-selvedge/README.md), where two readers
noticed excess exposed fingers. Preserve hooked and open poses as
transfer evidence. Do not infer that every free finger must show
in a copy. Do not waive hand legibility or specify a visibility cut.

The two recent interventions changed line contrast and the mechanical
turn separately. Both failed the unprompted read. End local wrist
comparisons. The next copy needs a whole gesture with a coherent
hierarchy of visible shapes, including the actual overlap of hand
and drape, the down-left gaze and torso, and the quiet space between
the figure, streamers and foreground light.
