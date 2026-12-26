# Load through the wrist · 26 December 2026

50 is [pivot](../2026-12-26-pivot/README.md) 87. It held the edge
physically, yet readers repeatedly saw a rod. Its exposed forearm
started too far out and had little change of breadth below the cuff.
Both single readers also saw parallel hair at the arm and a heavy fringe.

## Two related drawing decisions

24 shortens the projected reach of the lower arm, bringing the elbow
from (921,675) to (903,682). Keep the wrist at (808,836) on the same
selvedge. Turn the cuff and its guided strand with the upper arm.
Narrow the exit, then let the forearm swell just after the elbow and
flatten into the wrist. The fuller side follows a bowed centreline.
The fixed lengths are drawing-plane assumptions for this view.

93 uses the same arm. Open the fringe clefts higher on the brow.
Separate three increasingly fine tips by direction, thickness and
pressure. Start the long split at the actual cuff strand fork. The
outermost lock bows up and out before meeting its old seam. Let the
rear fall narrow behind the shoulder and open beyond the elbow. The
front lock runs close to the temple before passing through the moving
cuff guide. Release its ink as the two banks turn edge-on. This is a
whole hair treatment, not an isolated test of one lock.

## Regression caught before rendering

The first version reused the skirt slope variable for the moving arm
section. The wrist was fixed and grip visibility passed, but the index
crossed the cloth at hip offsets (0,8), (−8,0), (−8,−8) and (−8,8).
The slope now has its own name. Compare every palm, thumb, finger and
train station with 50 at nine offsets in addition to checking contact,
depth and visibility. All nine pass. Both poses pass projected reach
and arm clearance over 81 combinations of lean, turn and hip. The
changed locks have consistent triangle winding and no detected crossing
with other surfaces at eleven turns. Their root and return seams meet.

## Rebuild

Run `bash docs/evidence/2026-12-26-flow/replay.sh /tmp/flow` from the
worktree root with a fresh destination. Give isolate.py the three
build directories in order pivot/turn, load, split, and poise/compare.py
their artwork.svg files in the same order. Pipe checklists.txt to
scripts/portrait_scores.py. Geometry probes were run separately.
The slope fix only changes the finger calculation. Strict support
and point equality were checked on the corrected sources. SVG and
normalized reports repeat without the teacher. Both builds pass the
manifest, detail pane and duplicate native checks.

| plate | 11 tests | edge F1 | colour distance | native SHA256 prefix |
| --- | ---: | ---: | ---: | --- |
| 50 reused | — | .331 | 32.8 | 35e59be8adcf |
| 24 | 256.035 s | .338 | 32.5 | d3f675d242b7 |
| 93 | 255.516 s | .336 | 33.3 | 1678280afcd3 |

## What was exposed

Projected areas from horizontal half-row sections of visible SVG
fills before ink. The two fixed windows are 128 units square.

| window and surface | 50 | 24 | 93 |
| --- | ---: | ---: | ---: |
| (672,160) hair | 10990 | 10990 | 10144 |
| same, face | 2027 | 2027 | 2584 |
| same, upper lash | 521 | 521 | 524 |
| (864,480) hair | 4175 | 4920 | 2784 |
| same, sleeve | 4040 | 3284 | 4929 |

More skin shows above the eye with little change in lash exposure.
The elbow change moves the cuff guide too. 24 actually exposes less
sleeve, a loss reversed by 93. Native changes from 50 to 24 fit
[764,1024) × [374,838). Changes from 24 to 93 fit [579,1024) ×
[171,814). The grip pixels below y838 in the hand window are identical.
The shifted arm changes 44 train sections, hiding about 44 more square
units. On 93 the three detail windows show right sleeve and collar,
cuff and arm, then eye and bangs. On 24 they show eye, sleeve and
hair, and the lower hair beside the arm.

| y | teacher pale run | 50 arm | 24 and 93 arm |
| ---: | --- | --- | --- |
| 680 | 874–919 | 892–941 | 881–921 |
| 710 | 854–916 | 866–919 | 853–910 |
| 755 | 825–874 | 835–884 | 826–875 |
| 800 | 801–846 | 810–850 | 808–845 |
| 830 | 790–829 | 796–828 | 796–828 |

The swelling immediately below the elbow is now present. The lower
arm remains narrow. Horizontal runs are not anatomical diameters.

## Review and decision

Both primary readers scored 93 alone before seeing 24/50 and 50/24
respectively. All three scoring readers returned RGB 127/204/191,
x717 twice and the seated figure and lower coral shard. Both primary
readers recognised blue, mint, navy, cream and coral. A correctly
paired the faces of 24/50 and arms of 93/24 but preferred 50's arm.
B could not distinguish arm geometry and slightly preferred 93.
B included the contour bit in C as well as in the modifiers on the
controls. Count it once. D split 4 versus 2 on all plates. The
independent third saw layered, aligned eyes, nose and mouth near
(660,325) and (678,358), unified hat and hands, no expression bonus.
D median 4. All missed the intended shy gaze in direct comparison.

93 scores **4/5/5/4/4.5/3**, the others **4/5/5/4/4.5/2.5**.
A overestimated leftward elbow travel, locating it at x804 instead
of 903. B and the third reader saw a hand around x675 y680 on the
shirt. The far arm ends by x615. The third reader also found the
real fingers around x829–856. Both spontaneous reads described a
hanging arm without a rod. Neither described a grip. Both still
found bulky hair and a compressed lap. No reliable preference or
whole pass. No promotion. Retain 93 as a contact study.

## Why the lap loses its bound edge

Run 2026-12-25-laprise/bands.py on 93's native check. At y780 both
colour splits find navy x424–456 and x730–754 on the teacher. The
draft has only short runs at 489–494, 730–734 and 791–795.
The whole-scene depth probe return.py distinguishes two mechanisms
before ink. At y780.5 the free facing covers the stripe at x732–762.
At x400–492 it wins without any such stripe underneath. At y840.5
the seated stripe finally shows at x526–538, well beyond the
teacher's knee turn near x480–503. Test the material course and
the folding path together. Earlier laprise changed the weave alone.
Avoid painting over the visible winner or counting more exposed
skin and fabric as proof of a better drawing.
