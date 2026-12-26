# Putting the shoulders over the knees · 26 December 2026

56 reuses [facing 82](../2026-12-26-facing/README.md).
94 uses the [seated hinge](../2026-12-26-flex/README.md) at 6°.
That raises the near knee by 37 and the far knee by 67, while
moving the middle of the belt up 16. A larger swing would move
the far knee deep into the foreground light. The light stays put.

21 keeps the same thigh supports. Take the rib cage forward by
the previous counterlean and yaw it from 31° to 36°. Carry the
collar, bow, shoulder seats and head from the same supports. The
near shoulder moves from (861,445) to (828,443), elbow from
(903,682) to (891,675). Both solve to the same wrist (808,836).
Yaw also narrows the projected belt. This tests a coordinated
pose, not yaw alone.

## Checks

From the root run `bash docs/evidence/2026-12-26-coil/replay.sh /tmp/coil-new`
using a fresh directory. Before rendering, both poses passed the
arm length, cuff, wrist seam and transverse intersection probes
at 3°, 6° and 9° for the forearm, upper blouse and lower garments.
Both passed strict grip and contact at nine hip offsets. The new
upper pose also passed the eye, hair root and sleeve guidance
checks in gesture/pose.sh. None of these tests establishes a
perceptible gesture.

Both isolated builds repeated SVG and normalised reports without
the target, passed the manifest and pane checks, and reproduced
the native PNG byte for byte.

| plate | 11 tests | edge F1 | colour distance | native SHA prefix |
| --- | --- | --- | --- | --- |
| 56 | reused | .342 | 33.2 | 32823aabca54 |
| 94 | 237 s | .312 | 40.2 | 10643c161169 |
| 21 | 246 s | .283 | 43.2 | 34545b9a5b7d |

## The turn below the far knee

Run train.py with the native check images in table order. It uses
the cool dark family of laprise, excluding navy. The two new plates
share both left detail windows (origins 96,736 and 96,864). The
first covers train and cream return, the second also the inner
return. The third shows cuff and hair on 94, face and far eye on 21.

| row | teacher | 56 | 94 and 21 |
| --- | --- | --- | --- |
| 784 | absent | absent | 119–231 |
| 816 | 160–234 | 149–237 | 86–237 |
| 880 | 83–208 | 58–219 | 152–219 |
| 912 | 105–232 | 93–222 | 177–222 |

The leftmost long run turns back between rows 848 and 912 in
the teacher and control. With both thighs raised the turn is
already happening by 848. The far knee sets the phase of the
hanging train independently of which way the shoulders face.
The outlines disagree in opposite directions above and below
the turn. Translating the whole skirt sideways cannot fix that.

## Blind evidence

Two calibrated readers (127/204/191, x717 twice, seated figure,
upper right head and coral shard) saw 21 first, then 94/56 and
56/94 respectively. Both identified mint, blue/navy, cream and
pink. A confirmed B5 yes and B6 no after transposing those bits.
Run `.venv/bin/python scripts/portrait_scores.py <docs/evidence/2026-12-26-coil/checklists.txt`.
All three **5/4.5/4.5/3.5/4.5/5**. No two-point split within
this pair. 56 was 4/4.5/4/3/4/2.5 in its previous panel. The
change in F on identical input exceeds any within-panel gain.

A weakly preferred 94, B tied 21 and 94. A saw a larger shard on
94 than 56. The foreground rim is identical (SHA prefix of its
Python repr 5d1027b787). The underlying dark field changed.
Both put a second hand near (665,650–680) on 21. This is the
blouse fall at x664–701. Far arm x581–614. A took the elbow
for the wrist. The palm is at x794–854 y834–876 on both.

Separate unprompted reads saw hovering or sitting on 21 and
sitting or leaning on 94. Both saw a hanging arm. Both described
a shortened upright trunk. The supposed shirt crops on 94 are
actually lower skirt folds. Both missed the hand action. A saw
eyes too small, the open reader on 21 saw larger eyes. These
are insufficient grounds to rescale them.

Keep 56 for the return. No promotion. The common hinge both
moves the far turn and shortens the torso by lifting the belt.
The forward lean also brings the chest closer to the belt axis,
reducing the projected slant. Separate the thighs and support
the waist from the pelvis before judging the need for further
shoulder rotation. Test whether a lower waist with the far
knee held can carry the shirt across the lap without a false hand.
