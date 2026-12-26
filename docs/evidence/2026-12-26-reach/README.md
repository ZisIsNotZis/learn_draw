# Following the far arm · 26 December 2026

The [vault](../2026-12-26-vault/README.md) showed why exposing more
forearm might fail. The sleeve disappears behind the bow and the lower
reach behind the knee. Test their relationship in the whole pose.
Keep the independent eye actions but return to the more downward
excursion (.30) and an intermediate lid (.49). A shift in expression
cannot be attributed to the arm.

## Construction

Carry the far sleeve around the turned rib cage. Its shoulder seat
remains fixed. Shorten the projected upper arm, give the puff more
ease and widen the band. Use its terminal rail for arm width and
origin. The second interval ends at the shaded elbow. The taper
turns from there toward a wrist behind the knee, between belt and
knee in projection. No hand has been added on the chest. Let the
gust catch the short tail earlier, then hang the inner corner of the
blue reverse under gravity. Release a little height from the lap
between the fixed supports, moving all layers together.

The first release (.13 of the rise) flipped 5–7 cell triangles in
each of nine hip poses. At .10 it flipped 2–6. The .02, .04, .06 and
.08 probes preserved orientations in all nine. Keep .06 for margin.
The cloth seams, hip grip, arm clearance at torso turns 26–36°,
shirt intersections, ribbon construction and end winding at scales
.85/1/1.15 passed. The controls in the eye independence test now
include the smaller excursion even when the artwork uses the larger.

## Native evidence

|Plate|Construction|Edge F1|Colour distance|SHA256 prefix|
|---|---|---:|---:|---|
|1361|vault reused|.347|32.4|17fcfcf87055|
|1362|discarded accidental palm shade|.350|32.7|9e2d4a6ce001|
|1363|reach|.349|32.7|961fc1b13d2a|

On 1362 the sleeve shadow material had been assigned to every flesh
surface. It coloured the palm and part of the digits. The change
outside the intended area was real. Both readers of that pair found
the hand clearer. The corrected surface selection restricts the
material to upper arms. Native difference 1362 → 1363 lies within
[794,857) × [834,896). Against 1361 all 19 checked arm and hand paths
and the entire near hand window are identical. The new load test
checks dye on every triangle. The rejected variant can be recovered
by assigning BentArm unconditionally inside flesh in the staged source.

|Opaque area before ink|Sleeve|Cuff|Far arm|Last visible arm row|
|---|---:|---:|---:|---:|
|1361|1430.9|178.5|1734.8|714.4|
|1363|2153.6|469.7|3016.7|759.4|
|1363 without bow|7457.5|846.5|4119.2|759.4|
|1363 without lower cloth|2153.6|469.7|3918.9|778.8|

The sleeve and cuff are more exposed. Yet the ribbon now covers
1102.5 units of arm, up from 158. At y610.5 no arm interval at least
one unit wide survives, and only about one unit of cuff. The arm
returns at y620.5 between x598 and 607. The section at y700.5
widens from x583–592 to 561–591. Greater area alone does not ensure
a connected reading through the elbow.

## Review

Both single reads saw a long hanging arm and uncertain seat. The
corrected draft alone suggested a second arm behind the bow but
its action remained unclear. Both reports locate the close-ups at
(864,480), (896,608), (896,672) over near hair, cuff and arm, clear
of the changes. Readers disagreed about whether these same strands
were too broad or narrow. All scoring readers measured 127/204/191
at the field probe, x717 at both tolerances, and identified the seated
head and lower pink shard in the teacher.

The corrected comparison used orders 1363/1361/1362 and the reverse.
[Both checklists](checklists.txt) give **4 / 5 / 4.5 / 3 / 4.5 / 5**
after averaging on each plate. A missed the readable nose and mouth,
B the hands. Neither judged the gaze dead-eyed after clarification.
B confirmed corresponding frame crossings but withheld the intentional
contour bonus. Both credited fingers, including a reported hand on
the blouse near x659–695, y660–701. These are hanging chest panels.
The actual far arm ends no farther right than x607. The near hand
is at x794–857, y834–897. Do not treat B5 as secure anatomical
recognition. One reader weakly preferred the control for gesture,
the other noticed the extra pink but no whole improvement.

The [initial panel](first.txt) saw only 1361/1362 in opposite orders.
C, E and F all split by two. The third reader found the far shoulder
unclear, the brim behind the head and the chest panels short of the
skirt. Their median resolves these to 3/4/4. The hat has a returning
brim spanning depths −.024 through .356 under the foreground fringe
at .399. Behind the bow, both cuff endpoints meet the sleeve exactly.
Both drafts already have the blue reverse, despite the third reader
calling it an addition. First-panel vector 4/5/3/4/4/4 on both. Do
not combine panels as a trend or promote the erroneous plate.

**Decision.** Preserve the reaching construction for its transferable
joints but keep vault as the whole control. The near wrist and hand
are pale in the teacher around x823–837, y850–880. Rose appears on
the returning side around x858, y890–910. The accidental pink palm
does not justify a wrist-wide colour break. The shared failures are
the seated mass and implied hand at the blouse. Reconsider the
material grouping of the central panels, overlap onto the belt and
the turn from palm into the skirt as one narrative gesture. Seek a
clear reading from an unprompted viewer before relying on checklist
counts. Avoid another local bow or fringe sweep.

## Replay

From the worktree root with unused paths, run
`bash docs/evidence/2026-12-26-reach/replay.sh /tmp/reach`.
For comparison use the [vault replay](../2026-12-26-vault/README.md)
as /tmp/vault, then run compare.py with /tmp/vault /tmp/reach and
chain.py with the two artwork.svg paths. Pipe each checklist file
through scripts/portrait_scores.py separately. For both builds 11
tests passed (199.884 and 188.579 seconds), SVG and normalized
reports repeated without the reference, and both external checks
matched native PNG bytes. 23,628 faces, complete manifest. Optional
similarity unavailable without torch and open_clip.
