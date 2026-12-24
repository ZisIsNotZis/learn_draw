# Looking past the lower lid · 25 December

[The previous study](../2026-12-24-regard/README.md) moved a green
pupil inside a stationary two-colour iris. The pupil approached the
centre of the pink patch. The original keeps green above pink. Try
moving both pigment layers and the pupil together under the lids.
If the lower iris passes the eye opening it should disappear behind
skin. None of the studies uses an authored visibility cut.

## What can move behind an eyelid?

Start at templerise. The transverse and vertical maps of the eyes
differ. Evaluate a short downward turn on the narrower far eye and
use its projected displacement on both sides. This preserves the
relation of the coloured layers. It is a stylised projection, not
a physiological model. At the native pose, displacement in image
coordinates is (1.80,6.18).

A lower crescent sharing the bottom half of the sclera works on
the far eye. On the near eye a small area slips around the temporal
corner. The exposed fragments include x753–757 near y268–283.
Even the tallest part of the lower crescent cannot cover that
sideways motion. Adding pigment at the top does not cure the leak.

|Construction|Far leak|Near leak at yaw 29°|32°|35°|
|---|---:|---:|---:|---:|
|Lower crescent, glideiris|0|0.21|5.51|14.55|
|Taller iris, vaultiris|0|0.21|5.54|15.03|
|Wrapped skin, socketglide|0|0|0|0|
|Wrapped skin, socketvault|0|0|0|0|

Areas in square drawing units. In exposure.py, first measure the
uncovered iris beyond the sclera. Then subtract the same scleral
triangles from visible pigment and glint fragments after actual depth
clipping. For the nominal socketvault near eye the first area is 78.60
and the second below 0.000001. The two failed constructions stop here.
At each yaw, repeat with rolls −2°, 1° and 4°. The final lids meet
around the outer corner and share the opening's actual vertex chain.
Pupil and glint remain fully exposed. This test concerns fills, before ink.

## Control the cost of the new skin

socketstill adds the lid surfaces and leaves all underlying geometry
in place. The new skin sits at depth .377, behind the existing lash
fold and in front of the iris. The far temple lock at .362 loses
about 0.29 square units, from 443.80 to 443.52 in exported fills.
The control differs from templerise in a rectangle [621,763) ×
[239,314), maximum absolute channel differences 9, 6 and 8.
Shared skin edges can affect browser antialiasing. Use socketstill
as the comparison for both moving studies.

socketglide changes only the two pupils, two irises and two rose
returns. socketvault extends the upper pigment under the eyelid,
keeping the lower halves unchanged. Check vertices with chain.py
at 27 combinations of yaw (29,32,35), roll (−2,1,4) and nod (6,9,12).
Exposure is checked at the nine default-nod poses only.

|Native section|Far lash contact|Near lash contact|Near green above rose|
|---|---:|---:|---:|
|Original|—|—|8.7|
|socketstill|2.48|3.70|8.1|
|Earlier pupil alone, templegaze|—|—|1.5|
|socketglide|−3.27|−2.05|7.7|
|socketvault|3.26|4.78|7.7|

Contact is signed overlap of the iris and upper lash intervals on
the pupil midline after removing roll. Negative means a gap. Positive
centre contact does not guarantee contact across the entire pupil.
The near sample range still includes a gap of 1.64 in socketvault.
Colour centres use the prior colour.py at margin 15. The rose centre
moves a little under clipping. The comparison confirms the benefit
of moving the pigment together, without proving an emotional effect.

## What people could see

The three native head pairs in opposite orders elicited one slight
preference for socketvault and one tie. Both readers of the three
enlarged pairs found ranking unreliable. They noted round, evenly
open eyes relative to the original. The brows and eyelid geometry
are identical across these three trials. A perceived change in their
expression cannot be assigned to a change in the brow line.

Two fresh single-image readers saw the original looking slightly down
and left, with one uncertain about the vertical component. Two others
saw socketvault looking left but one saw slightly up, the other forward.
Both groups saw a calm expression. This is still short of the intended
downcast look.

## Is the reflection a separate cue?

On the near side, a small bright island at (722,268) in the original
is above the green point (725,275). The brightest patch by a threshold
of 240 instead sits near (721,288). The lower patch can merge with
sclera as the threshold falls. Treat these as observations of colour,
not two proven highlights. In socketvault the upper spot is near
(725,258), roughly 17 above the pupil. Two of 72 far glint perimeter
samples lie off the iris at nominal pose, 16 at yaw 35°. A reflection
can cross the iris boundary, but this changes its contrast.

A first attempt at an eye-relative offset of .31 allowed the glint
to cover the far pupil, reducing its visible area from 43.30 to 41.32.
Stop before rendering. glintseat keeps the original .38 separation
and translates only the glints with the same excursion as the iris.

All sampled glint vertices now lie inside the iris. The near white
spot moves to (727,264). The only changed fill paths in the exported
SVG are the glints, the blue iris layers and the far sclera. One
reader of glintseat alone saw left and possibly forward, the other
left and possibly down. Of two reversed-order comparisons at triple
size one slightly favoured glintseat and the other tied both.
Retain glintseat as a working study with socketvault as control.
The evidence for a gaze improvement is weak. Stop moving the eyes.

## Whole reads and the next structural question

Four fresh whole checks, one per variant, remain provisional. They
disagree on size, finding the eyes either too large or too small.
All report simplified hair, weak clothing folds or awkward hands.
Region 1 at (960,576) includes hair, sleeve, arm and cuff. Region 2
at (0,768) covers cream cloth and train despite a neck reading.
Region 3 at (512,832) covers apron, lining and train. None measures
a change to the eyes or the shirt.

Check the shirt independently with blouse.py. For each 3D mark,
measure projected length along the renderer's visible sample runs.
Drop one group at a time from the depth test, keeping the same
mark and all other triangles. All six lengths are unchanged on
removing the bow. Removing both hanging fronts exposes more of each.

|Mark|Authored length|Visible|Without loose fronts|
|---|---:|---:|---:|
|Far tuck|73.7|5.2|53.6|
|Far lower pinch|16.8|6.0|16.8|
|Far upper pinch|20.3|5.7|20.3|
|Near tuck|114.1|37.7|93.6|
|Near lower pinch|24.1|13.9|19.7|
|Near upper pinch|25.3|11.3|25.3|

This identifies occlusion, not a mandate to show the buried lines.
Check which folds belong on the outside cloth and where tension
actually enters each panel. A crease on the lining need not continue
through the material above it.

## Replay

Run `bash docs/evidence/2026-12-25-globe/review.sh` from the root.
The project environment and local Chromium are required. Seven
prepared sources matched fresh replays. All four new isolated builds
passed 11 tests and duplicate PNG checks. Both comparison sizes were
verified against native crops. Edge F1 and colour distance are alarms.
No baseline promotion or whole-figure pass.

|Study|Review|PNG SHA-256 prefix|Edge F1|Distance|Test seconds|
|---|---|---|---:|---:|---:|
|templerise|p952|e9efd0c63ec9|.315|39.7|reused|
|socketstill|p958|03573ef03911|.315|39.7|188.1|
|socketglide|p956|47be800be79d|.317|39.7|206.3|
|socketvault|p957|40783196f38d|.317|39.7|195.3|
|glintseat|p963|4c0811dfdb44|.316|39.7|167.8|
