# Follow the two knees · 24 December

Keep **turnseat** as a construction study. The near crease moves with the
knee, both banks at the hip lead toward the far shin and the far turn
stays on one material row. Two local readers preferred it. The seated
pose still fails an unprompted read. Do not promote.

## Where the lines come from

The [apron study](../2026-12-24-loop/README.md) left an isolated bright
diagonal below the hanging loop. In bridgefold the hip valley and its lip
start together at (604,903). The lip runs down **right** to (652,965).
In the original, two lines below the loop head down left. In a separate
fan, a transverse pull from the far knee and a falling crease meet near
(480,822). Check the original at (0,706,848,318). At y=856, 874 and 895
the falling line crosses x≈435, 411 and 386. These are visible strokes,
not joints. The old study joins the two lines at (414,847), more than
two train columns toward the far shin. At x=240 the facing covers the
train at y=871–873. At x=295 it still covers it at 867. The old visible
transverse spans run from x=135 to 242 and 295 to 414.

The rose light crosses 70 of 229 visible units of that old transverse
stroke. It crosses none of the hip lip. Screen blending reduces the
length-weighted RGB separation between the transverse ink and flat
cloth from 45 to about 40. **It cannot split that path.** threads.py
uses segment midpoints and linear interpolation of the SVG stops, with
no antialiasing or other ink. This is a contrast estimate, not a measure
of readability. Occlusion comes from the triangle depth test.

## Test the attachment before the drawing

- **kneefan** locates a loaded material thread below the near knee,
  carries the pull into neighbouring threads and lets the groove drift
  toward the shin. The transverse line supplies the other side of the
  fan. A separate short vertical lip would add a third spoke.
- **hipfan** reverses the narrow side of the recessed hip fold. The
  valley and reflected lip descend left from below the hanging apron.
- **twinfan** combines them. Only the train grid and the corresponding
  paths change in this first comparison. The switch in root position
  follows from loading the knee. With knee x=468,480,492 the original
  root moves 415→414→414, actually losing 1.19 units. The new root
  follows 468→480→492. All 25 positions have positive projected
  triangles on the hanging train. But the transverse ends at x=407
  and the falling line starts at 472. The shared root is hidden.
- **fanfacing** folds a third of the loose facing back at the knee.
  The train and its marks stay fixed. Across 25 knee positions plus
  eight additional hip positions, the transverse now reaches the
  falling line in a single visible run in all 33 lower garment tests.
  In twinfan all 33 had two runs and a hidden knot. **fantip** lowers
  and narrows the far return, **fanboth** combines these edits. The
  far turn also moves the hip origin one row in these last two tests,
  though the hanging length is fixed. Later variants decouple them.

## The far corner is a turn, not a point to place

Two fresh readers compared bridgefold, fanfacing, twinfan, fanboth in
that order and the reverse at (0,730,740,294), 1:1. One favoured twinfan
and fanfacing but attributed the protruding dark tip to the wrong pair.
The other favoured fanboth. Check the first six consecutive dark samples
on each scan line using tip.py. The leftmost such run begins near
(55,894) in the teacher, (86,876) in all three unchanged far turns and
(40,889) in fanboth. At y=930 fanboth starts at x=72 against 131 in the
teacher. Moving the tip alone opens too much cloth below it. At y=842
it also misses the arch above it.

Use a common throat half a knee span below the ridge. **trainarch** opens
the dark arch earlier by gathering the pale facing faster. **trainroll**
flares the pale return faster below it. **trainarc** does both. Choosing
the row with least sampled width lets the crease root jump by 29.09
units during a one-unit knee step. This changes the reverse panel's row
count too. **turnseat** puts the analytic throat on material row 31 and
redistributes the adjacent rows. The train takes the same displacement
at its far edge and loses it across the shin. The largest step in the
same sweep is 0.514. Both facing grids retain positive winding. The
transverse is visible from (49,889) to (480,822). The dark tip is near
(50,889), with left bank x=117 at y=842 and x=116 at 930. These samples
check the reader's spatial claims, not an optimisation objective.

A second reverse-order pair saw fanfacing, turnseat, fanboth, trainarc.
Both selected turnseat on the left contour and entry of the long fold.
Neither confirmed that this suffices at figure scale. The pink foreground
and double rim remain distracting. Three fresh single-image reads of the
gesture b crop (fanfacing, fanboth, turnseat) allowed floating or could
not name the support. The last saw a suggestion of support in the skirt
and arm but could not tell sitting from standing.

## Whole checks and replay

Ten independent five-image reviews still report broad hair masses, weak
garment articulation and uncertain pose or framing. The head was variously
called larger and smaller with no changes above y=765. The expanded panes
at (800,416) and (416,896) are respectively hair on sleeve and dark train
under light. The warm patch alone does not identify a limb. The third
pane starts at (32,864) for fantip and fanboth and shows the far facing,
reverse and train. For the others it starts at (608,896) and includes
the apron, lining and train.

Run `bash docs/evidence/2026-12-24-kneeroot/review.sh` from the worktree
root. It collects the individual commands, building without the teacher.
All ten new suites passed 11 tests each (199–235 seconds). Each new variant had two identical full-resolution checks, nine hip
contact cases, sleeve yaw 26–36° and a 25-position knee sweep. Joint
and far-turn tests cover the subsets in the script. Plate panes were
verified against the sources. The following alarms do not rank the art.

|Study|Edge F1|Colour|PNG SHA256|
|---|---:|---:|---|
|bridgefold|0.281|45.7|49a639684ae53e6d286e31c76949816927e138d16380980ec6582250a9792223|
|kneefan|0.281|45.7|6a7fb7b0ff062ba22eaa6a22806db6d975b231f5f61cbf31b6a4b5fd185c5471|
|hipfan|0.281|45.7|b9d074f709ac7316ada06e23456cfabec6ba1298f970c0ce672243947af87c59|
|twinfan|0.281|45.7|eab3daeb83a3b3bfddbe4672c416397b2e89736437034d0e43bcba0ff9afa509|
|fanfacing|0.287|45.4|ec61d9b940bc8d1921ff0130ecff310d3237d38162ea9e5b84c160a96f4f249f|
|fantip|0.279|46.6|83e1646d0cc8cdb7b9057b1a6d4cd6322bb31d8bb1c6587bb737c967eca13e83|
|fanboth|0.285|46.4|40240ee9b17fa72c1713d6e86aa9f8428ca9079f2bd0c64d9b3960ced5cdf78b|
|trainarch|0.283|45.3|b8115fde1b954211d7be40e90f212d784c31a320ad3b230c9c9b1f37259e1aa6|
|trainroll|0.281|45.5|cae2578b384f5bf2c31bca7e06615c506ac05431c46c7c1cfe12fc6f109ddbe7|
|trainarc|0.282|44.6|86a9f960d945ae32086969ef39af442e12f769eb1fc2acad3e9ca72e3581800e|
|turnseat|0.281|44.5|3045e2dac8890fe3a2b6e7f51b2910b055af99c7e04fc99ee0705efd6accd4c2|
