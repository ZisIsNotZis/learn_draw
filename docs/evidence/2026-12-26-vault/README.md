# An open eye can still look down · 26 December 2026

1351 compares a raised lash, curved fringe, cool brim shadow and grouped
fingers with [gesture](../2026-12-26-gesture/README.md), reused as 1352.
The measured low lid predicted a clearer downcast expression if the eye
opened further. The opening changed, but **both preferred the earlier
expression**. Do not promote. This comparison also reduced the downward
excursion of the gaze. It cannot isolate the effect of opening alone.

## Drawing construction

Lid closure weights a squared sine between the two eye corners. A separate
odd term rolls the near lid down at the temple. Gaze translates both sets of
pigment and reflections by the same displacement computed on the far globe.
A tapered brow arches above it. Two small lower lashes per eye grow from
the rim, three survive depth clipping. Raise and curve the two banks of
each fringe cleft separately in the shared swept frame. The rose shadow
follows the actual forehead behind the sockets, with the nape in the same
reflected light. Nose ink and the eye surround also change.

Keep the tilted knuckle rail and cloth-relative wrist. Open the thumb pad
away from the palm. Let the middle digits fall together, the little finger
peel away and the index hook behind the edge. Two short tapered strokes
leave the webs, avoiding full-length channels and false lines through the
centres of the digits. Both reach the SVG. Across nine hip offsets palm
coverage remains 88.27–96.96 and the cloth hides 107.34–113.62 square
units of index. At rest 38/46/68/99 percent of finger fills survive,
with wrist, knuckles, outer contour and collision checks intact.

## Independent checks

action.py separates four combinations of lid closure and gaze for each
of 27 yaw/roll/nod poses. Changing closure moves only the lash and upper
lid outlines, preserving both canthi. Changing gaze moves only pigment,
pupils and glints by a common vector. The shade stays within the face.
At nine default-nod poses both spots remain over the iris, exposed pigment
outside the opening stays below 1e-6, and all pupils and highlights remain
fully exposed. These tests concern geometry, not emotional effect.

The sustained dark band at x633 spans y249–256 (teacher 248–255, 1352
255–262). At x735 its lower edge is 252 (teacher 253, 1352 261–262).
At x753 it stops at 256 against 268 in the teacher. The iris and lock
also cross these sections. Do not extrapolate a lid shift to the corner.

## Whole judgement

The free read reported a smaller face, stiff arm, simplified skirt and
straight layers of hair. All three verified windows at (864,480),
(896,608), (896,672) cover hair with sleeve, cuff or arm. None shows
the skirt or eye. Two readers scored in opposite orders, before any
interpretation was shared. Both located the target field RGB 127/204/191,
inclusive rightmost x717 at ±20 and ±25, seated pose, head and pink lap
shard. [Checklists](checklists.txt) give the same vector on both plates.

|Reader|A|B|C|D|E|F|
|---|---:|---:|---:|---:|---:|---:|
|v65a|4|4|5|2|4|3|
|v65b|4|4|5|3|5|3|
|Pair|4|4|5|2.5|4.5|3|

A corrected 1352 D from 01010 to 11010. Three positives score 2.
B initially questioned proportions and fingers and gave 1351 an
expression penalty. On native verification B confirmed proportion and
finger ticks and withdrew the blank-face deduction. A separate B read
started on the original disagreement scored 3 on both (101110). Its
proportion concern remains, but the primary pair no longer differs.
A called the new eyes livelier, B more forward. Both preferred 1352
for the downcast cue. Neither found a better pose. Both missed the
far arm and criticised a stiff connection from torso to lap. Both
missed flatness and mid-frame richness despite the existing ribbon tails.
The same 1352 previously received F5. Do not infer a new loss from this.

## Why a larger forearm alone is unlikely to work

All three body reads failed to find two arms. The third reader placed
a hand-like detail at x650–700, y635–700. This is the blouse. The far
arm lies at x581–618, y608–714. Use reveal.py to omit competitors in
the depth calculation only. Areas below are before ink and light.

|Omitted|Far sleeve|Cuff|Arm|Last visible arm y|
|---|---:|---:|---:|---:|
|None|1430.9|178.5|1734.8|714.4|
|Bow|6134.0|331.5|1892.8|714.4|
|Lower cloth|1430.9|178.5|3207.6|783.8|
|Both|6134.0|331.5|3365.6|783.8|

The bow costs little forearm but most of the upper sleeve. The lap hides
the lower reach. The [tail](../2026-12-25-tails/README.md) and
[lap](../2026-12-25-lapedge/README.md) trials shifted each blockage
separately without whole preference. Test the far sleeve, elbow, cuff
shadow, turning ribbon and knee as one linked action. Retain the earlier
gaze while separating it from aperture. Do not invent a hand on the
placket or choose a lean from the unsupported head-size reports.

## Rebuild

Run `bash docs/evidence/2026-12-26-vault/replay.sh /tmp/new-vault`
from the worktree root with an unused path. See reveal.log for omissions.
Pipe checklists.txt to scripts/portrait_scores.py.
The staged source repeats exactly from the patch. Image-free rebuilds
match SVG and reports apart from paths. 23,628 faces, complete manifest,
11 tests in 306.213 s. Both native checks match SHA256
17fcfcf87055778bc1f0ad85bebacfb8650fd9714b9f44fe30db7439cc8b09a0.
Edge F1 .347, colour distance 32.4, coverage .796. No torch/open_clip.
