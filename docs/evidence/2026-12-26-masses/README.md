# What joins the lap to the chest? · 26 December 2026

48 reuses [fork](../2026-12-26-fork/README.md) 89. 76 changes
reflected light on one piece of cloth. The belt shades the gathered
roots. The long tuck carries this shadow over the thigh. The short
one begins the turn away from the sky beside the arm. Interpolate
a signed field on each triangle including the irregular hip panel.
Split colour on that plane, preserve support points and depth.
This assumes the existing tuck layout and overhead light.

## Competing explanations

Run groups.py and bridge.py with native check PNGs as arguments.
Both read image.jpg first. Blur each binary colour family before
testing majority occupancy. At each probe take the modal connected
component in a 9×9 neighbourhood. The three single signs join shirt
to lap, arm and background. Each subsequent block tests five luma
cutoffs from 96 to 144 for left to middle train, middle to right train
and hair to hat. Plus means connected, slash separate, dash missing.
Colour can group unrelated objects. These are neither semantic masks
nor a score.

* The large rose chest group at blur σ8 centres near (673,521)
  in the teacher and (677,521) in 48. This says little about the tails.
* At σ8 the left and middle train join at all five cutoffs in the
  teacher and archived checks 79/21 and 80/83. They separate in
  81/95, 83/63 and 83/91. Both regimes drew complaints about pose.
  At σ16 even the teacher splits.
* At σ2 and 4 the shirt separates from the lap in the teacher
  and joins it in all five checks. At σ8 it joins in both. The arm
  stays separate in the teacher even at σ16 but joins by σ4 in
  all five checks. The sky connection at σ8 disappears in yoke 91
  without resolving the seated read.
* waist.py on repeat.svg finds the band at x632–749 on row 715
  and only x682–701 on row 730. The front already wins x588–680
  on that lower row. The teacher has a pale blue bank through
  x610–690 around y735. At y775 the front again occupies x790–815
  beside the arm starting at 818. Changing only the belt cannot
  address either interval.

Test whether this cool turn restores separation and whether readers
then identify the action more reliably with unchanged anatomy.
Replay with bash docs/evidence/2026-12-26-masses/replay.sh /tmp/new-mass
from the worktree root using an unused path.

## Results

11 tests passed in 189.672 s. Both builds without the reference
agree on SVG and normalised report. Both checks agree on PNG
4fe71d0d5243. Nine hip placements without detected crossings.
Edge F1 and colour alarms 48 .350/32.6, 76 .347/32.6.

The arm separates at all five scales in 76. The lap remains
connected. At σ4 on row 724 the shirt group spans x575–598
and 658–724. By row 732 only x569–634 remains. The far cream
fold bridges the turn before it reaches the apron.

A and B calibrated at 127/204/191 and x717 at both tolerances,
seated high-right head and lower pink shard. Both saw blue,
navy, mint, cream and rose. A read 76 first, B 48 first. Neither
found a substantial difference. A narrowly preferred 48 for
accents, B 76 for folds. B supplied C 10111 and F 111101 but
explicitly passed torso attachment and background and failed arm
attachment, flat style and midframe. Record in rubric order.
Run scripts/portrait_scores.py on checklists.txt.

A saw possible fingers at x640–700 y690. Here only band and
blouse front win. B missed the far arm. It spans x601–612 beside
the bow at y610 and x589–603 by y690. The near arm at y790 is
x812–851. Four fingers occupy x833–851 at y875. First look
read quiet, downcast, resting with the arm hanging. Comparison
found a stiff figure, blunt fringe, thick locks and awkward bow
crossings. Report panes start at (896,448), (704,192), (576,576)
over shoulder and hair, eye and fringe, ribbon and far arm.

Third reader passed the same calibration and found both shoulders
near (625,438) and (855,423), tracing the far arm behind the bow.
C resolves 5/3/5 to 5. Both **4.5/3.5/5/2.5/4.5/3.5**. Variation
between panels on the identical control exceeds the observed effect.
No promotion. Preserve the hip turn as a study of light. Next trace
the competing routes out of the bow and sleeve across the waist.
