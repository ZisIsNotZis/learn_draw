# Is gaze carried by the brightest spot? · 26 December

The [paired bright islands](../2026-12-26-rose/README.md) near
the bottom of the irises need not both be reflections. Two fresh
readers saw only the teacher's eyes at six times native size. Both
reported upper lights. One also identified a small lower light in
the near eye. Both allowed an inward, slightly downward gaze and
expressed uncertainty about the small green shapes.

## Construct first, then compare

Keep the pupil, pigment, lids, hair and colour fixed. Translating
the upper spot straight down across the projected pupil left only
33 of 72 samples inside the far eye at the nominal pose. Adding a
lateral displacement put all 72 outside. Following the curved
globe in both dimensions instead pushed the near spot through
the opening at several rolls. Reject both constructions before
rendering. A corneal reflection can be occluded, but a smaller
exposed area would confound this comparison.

Carry the centre laterally with the globe and mirror its vertical
distance about the projected pupil. Independently displace the
source toward image left by .16 horizontal eye radii. Preserve
the projected shape and area. A fifth case divides the area
between the original and the lower displaced centre. Both are
on the corneal plane. Scale lengths by 4/5 and 3/5 respectively,
so the squared factors sum to one. The coupled case tests area
redistribution, not a change in the number of equally bright
full-size spots.

|ID|Construction|Far centre|Near centre|F1|Colour distance|PNG SHA-256 prefix|
|---|---|---|---|---:|---:|---|
|1234|forklight|632,269|727,265|.338|34.5|1ccfc35f1265|
|1241|lowlight|637,287|726,285|.339|34.5|31205b89a52f|
|1242|sidelight|629,269|723,265|.339|34.5|c239acd0aa68|
|1243|lowrim|634,287|721,285|.339|34.5|5d4fbe7fb174|
|1244|twolights|1234 + 1243 centres|same pair|.339|34.5|f9a25ed64673|

Centres are rounded mean vertices. F1 and distance are alarms.
The nominal visible areas are 17.646 and 32.209 square units in
each version. The reflected shapes, iris fills and occasionally
the tessellated sclera change. The sclera area change stays below
.001. No pupil, hair or lid path changes. All report regions agree
byte for byte with the control.

Across 29°, 32°, 35° yaw and −2°, 1°, 4° roll, no exposed pigment
or reflection escapes the opening. The pupils and spots retain
their full visible area. In sidelight and lowrim some spot vertices
pass the pigment boundary at other poses. At 35° yaw, 4° roll,
50 and 54 of the 72 lowrim samples still lie over pigment. The
remainder are over the eye white. Both twolights spots fit the
pigment at the nominal pose. The smaller lower return stays inside
it in all nine. Occlusion and contrast are distinct.

## Independent reads

The four single five-image reviews report stiffness, simplified
faces and hair and sleeve overlaps. The first crop (0,768) contains
cream fold and train, despite shoulder diagnoses. The others
(896,512) and (960,704) contain sleeve and hair, then arm and hair.
None can distinguish changed geometry there.

At native head scale, one reader saw 1242/1244/1234/1243/1241
then the teacher. The other saw the reverse. No expression cue
was supplied. The first saw drafts looking left and slightly down,
teacher nearer level and more alert. The second saw the teacher
looking left and slightly down, drafts nearer frontal. Both grouped
the drafts closely and saw subdued expressions. At sixfold eye
scale with teacher first and opposite draft orders, one tied all.
The other weakly favoured 1242 for highlight placement and saw a
rounder near eye in the teacher. Both whole comparisons of 1234
and 1244 tied in reverse orders. Keep forklight. No new score or
baseline. The evidence does not justify a lighting change for gaze.

## Where could the corner go?

The teacher's largest dark component in [690,800) × [230,310)
ends at x781 on y265–267 at three maximum-channel limits (45,
65 and 100). This is the thick outer lash in the enlarged teacher.
The control has no component at 45. At 65 the largest reaches
x769 on y259–262. At 100 it extends to x777 at y291–294, a different
height affected by adjacent contours. Do not use this as lash length.

At y264 the authored lash extends to 773.2 and face to 775.5.
The front right lock takes over at x772 on y264.5. At y268 the
face ends at 775.7, the lock begins at x773 on y268.5 and the
lash has ended. At y275.5 only two samples of eye white (756–757)
separate iris and lower lid, followed by skin and the lock at 774.
The near lash, opening and lower return are inside the face at
all nine poses. Extending the lash alone toward the teacher's
outer turn would exhaust the support or hide it. Examine the
temple's relation to the lock and the corner before drawing a
lower lash. The dark component is a location check, not a point
to fit. Keep the upper cheek width under review.

## Replay

Run `bash docs/evidence/2026-12-26-glint/replay.sh "$(mktemp -d)"`
from the worktree root. Forklight was reused. Each new isolated
build passed 11 tests in 227–253 seconds and two external checks
agreed on native PNG bytes. Twolights declares both returns with
the eyes. It has 23,495 faces and no missing or undeclared parts.
