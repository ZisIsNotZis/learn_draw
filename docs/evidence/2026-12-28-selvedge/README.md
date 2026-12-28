# Selvedge · the tied strip and the suspended ends

[Join](../2026-12-28-join/README.md) left the blue tails hard to
trace. The depth model already carries one strip from the airborne
fork through the collar pin and the two wings to the falling fork.
The navy placket is a two-column facing on the shirt, separate from
that strip. A fine centre line alone does not explain its width.

## A turn in the fabric

With 2026-12-25-tails/turn.py on image.jpg and Join, grow the blue
field from (570,640) at three colour tolerances. The connected blue
on the falling end starts at y600–601 in the teacher and y610 in
Join. At y660 the teacher still shows both corners across x544–585,
while Join has already drawn in to x577–587. This suggests release
earlier at the shelf and a longer hang after the roll.

The [prior line comparison](../2026-12-24-bowpath/README.md) found
no clear win for notch ink or straight pleat rays alone. Here bend
the wrap toward the hanging end, narrow it under tension and tilt
its width vector. The upper and lower creases take unequal lengths
on each wing. Reuse the diagonal splits and terminal ink from
pleatink. Keep pin, knot and every depth plane. Raise the turn
and let the loose corner drop beyond the other.

Raising only the turn passed both terminal winding checks but
introduced a second reversal. Counting front triangles per course
from the hanging fork inward gave 2,8,8,6,7,8 after six zeros.
Raise the approaching shelf as well. Now the transition is 1,7,8
and stays at eight. The long tail gives 1,4,7,8. turn.py checks
the entire sequence at three scales, with single visible intervals
for each crease and complete cuts under self-occlusion. This is
a guard against a second turn, not a guarantee of a readable fold.

Run bash docs/evidence/2026-12-28-selvedge/replay.sh NEW_DIR.
The ribbon proof checks common triangles for each short stroke,
depth slices, the collar pin and scale covariance. The inherited
shirt test checks exposure at eleven turns and removal of bow and
waist band at opposite ends of the exposed placket.

## Whole drawing

Native SHA-256 53454e6299d045b68bb0cf31764c97fb8bc39f1453b5473e99c72567eeff701f.
11 tests in 331 s, identical isolated builds and check images,
inherited geometry checks passed. F1 .446 and colour distance 26.9.
Run isolate.py with Join and Selvedge plate directories. Changes
lie within x422–762 and y477–686 inclusive. 39 paths differ, including
the revealed far arm, cuff, waist wing and shirt. The placket is
visible from y592 to 682 at 31°. Both cut lines survive. Blue begins
at y600 and continues to 682 at all three tolerances, but at y660
only x574–588 is left. The short tine ends early.

An unaided reader traced both ends within a few units of the
projected tips, yet still questioned whether the long end was an
independent sash and lost the second connection near (600,590–610).
The blue-green shape by the hip includes the rear waist wing.
Finding the tips did not establish their origins. Neither the eye
nor the hand changed. Do not attribute different readings there to
a local change in facial or hand anatomy.

A called the right pom a single blob. On both native images take
eight-connected rose components with R>160, R−G>30 and R>B.
The right ornament spans 80×95 in the teacher and 80×81 here,
with 5168 vs 5226 samples. Similar area conceals the shorter drop.
Check the oblique lower lobe rather than simply enlarging the puff.
Regions begin at (960,640), (896,512) and (704,256). They contain
neither the ornament nor the hands. Hand and panel ownership from
Join remains applicable. Palm and thumb overlap train, digits do not.

## Scoring

All three located the seated figure at right and pink angular overlay,
RGB 127/204/191 and x717 at both channel tolerances. A and C initially
misread 20 as a spatial window. Only full-frame measurements count.
Use the final binary answers, not the readers' inconsistent sums.
A revised pose match to yes. Both marked the face blank. A and C
accepted the wave despite simplification. B did not. All rejected
F1 and F6, saw related mint, navy, cream and pink and questioned the
eye alignment. A and C missed the hand. The gradient objection does
not establish uniform teacher paint (see Current).

Run scripts/portrait_scores.py with checklists.txt on stdin.

    A 4 3 4 1 4 3
    B 3 4 3 3 4 1
    C - - - 2 - 3
    3.5 / 3.5 / 3.5 / 2 / 4 / 3

Retain Return. No promotion or claim of visual preference.
