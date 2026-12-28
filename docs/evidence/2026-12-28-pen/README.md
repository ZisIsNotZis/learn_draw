# Which lines survive? · 28 December

[Return](../2026-12-28-return/README.md) separated the cream masses
without clarifying the action. Its narrow dark accents were scarce
over much of the figure but more frequent than the teacher at the
lower face and wind. Test drawing hierarchy while holding the painted
surfaces fixed. Does a reader follow the arms to the cloth, recover
the expression and see the seated weight? A stronger outline alone
cannot pass.

## Trace each stroke

Use the staged source matching each plate. Run audit.py with artwork.svg
and check1/draft-fullres.png. Run cover.py on Return. The first three
numbers in before.txt and after.txt are projected length in the drawing
definition, exported length after depth clipping and sampled length
inside a six-unit frame margin. Tapered lines use the midpoint of the
two exported banks. At each segment midpoint sample native luminance
on its normal, searching the central ±.6 for the darkest sample. Compare
with mean luminance three to five units away on either side. The last
two columns give percent of sampled length darker than both banks by
30, or darker than at least one by 60. A pale limb against navy can
read through the fill step even without a separate dark stroke. The
test cannot distinguish that from ink on its own.

* Both shirt tucks vanish. cover.txt finds 35 far and 45 near samples
  behind the corresponding hanging panel, the rest behind the belt.
  Put the release fold on each actual outer leaf, running from the
  lower compression bank toward its hem. Keep the hidden lining hidden.
* Both arm contours survive most of their length. The outside hand
  contour has a strong one-sided step on 95% but a two-sided valley
  on 2%. Give the arm a distinct dark pen. Keep finger width and web
  taper to protect air between digits. Use darker wine on bow edges
  and taper the gathers toward the wings.
* The train ridge survives for 438 units yet both responses are 1%.
  Deepen valleys and vary pressure over their length. Restore a light
  bank beside the hip crease. Ease the wind tips into the sky.
* The nose survives in full. Turn its tip and release the ends. Take
  two flicks from each upper lash and a short fading return along
  each lower outside corner. Retain the lid, iris and hair depths.

Before the full check, the new pen exposed nearly coincident
warp/weft/diagonal intersections under the grip and a tight reversal
at the nose. Coalesce identical material parameters to 12 decimals
and open the turn. proof.py triangulates the exported pen envelopes
of the changed pressure families across three chest turns by three
responses. It also checks tuck endpoints and lash attachments.

## Replay

From root run `bash docs/evidence/2026-12-28-pen/replay.sh .tmp/new-pen`
with an unused destination. To examine either source separately put
the plate's .scratch/35-r1-articulated-study/evidence/A-full-figure-v2
directory and the plate root on PYTHONPATH, in that order. Run
compare.py on the two SVGs in table order.

|ID|source|F1 / distance|native SHA-256|
|---|---|---|---|
|45|Return reused|.434 / 27.4|723af4a255c7c59284b60772702e3a58547f94ed1077cf32852968263ee74326|
|79|Pen|.452 / 27.7|852edd9c9cb0b99830bee13f3f79cc209d3c092a58aa19a845ef86afd6a45eda|

Both teacher-free builds and both native checks agree on 79.
11 tests in 194.845 s. Inherited pose and Response verification
passed. compare.py finds all 179 non-mark elements unchanged.
190→196 visible paths, 165 changed, none lost. Both releases and
lower corners survive, one flick per eye survives. The two-sided
response on the hand edge goes from 2% to 98%, the train ridge
from 1% to 56% and the upper bow edge from 2% to 51%. Using
Return's ink.py on 79 (windows.txt), wrist valleys increase and
wind valleys recede, while the eyes change much less.

## Independent evidence

Native read on 79 recovered sitting with legs folded, slightly
worried downward look and hanging arm. Still unclear support,
unfinished detached-looking hand and foreground interference.

A saw 79 first, B 45. Both found the seated figure on the right,
lower pink shard, RGB 127/204/191 and x717 twice. Both saw blue,
navy, teal, cream and pink, upright eyes and tiny facial marks.
A slightly preferred 45 for the cleaner bow. B slightly preferred
79 for a clearer apparent central hand. That location still contains
a shirt panel at (665,675) and (680,690), with belt at (680,720).
A saw the real hanging hand over the skirt. Neither credited E6.
B explicitly saw the seated token, treating pose mismatch as a
modifier. The report windows remain field, loose hair and near eye.
The [scale study](../2026-12-28-turn/README.md) contradicts a uniform
enlargement. No new placement or scale change occurred between IDs.

## What makes the wrist look detached?

Run wrist.py with the staged plate. wrist.txt gives hip offsets,
signed projected turn and three perpendicular widths. Travel from
three forearm intervals above the wrist to its centre, then toward
the middle of the palm. Measure the same wrist section normal to
each direction and the knuckle section normal to the palm. The
wrist shares all five vertices, yet the centre line turns 65–77°
and the same section projects to 30–32 across the forearm versus
13–18 across the palm. The knuckle arch projects to just 10–12.
This is drawing-plane foreshortening, not a measured joint angle.
Across rows 824,836,852,875,890 the mint light starts at x900 or
farther right and the rose stream ends before x340. Neither covers
the join at (808,836). Test continuity of the arm-to-hand turn
before blaming reflections or adding another outline.

## Decision

The third reader calibrated on the same four observations and saw
blue, navy, teal, cream, coral and pale blue-grey. F resolves 1/3/3
to 3 on both. C failed F1 and F6. The teacher sky is not strictly
flat either. At x340, y30→320 the teacher varies from (196,217,219)
to (209,219,223) and 79 from (199,216,220) to (216,221,223).
Preserve the perceptual failure. The bow fill silhouette is unchanged.
Run scripts/portrait_scores.py with checklists.txt on stdin.

Both **4 / 4 / 3.5 / 2 / 4 / 3**. No promotion. Preserve the
diagnostics, tuck routing and differentiated pen as techniques.
Do not iterate on ink alone. Test a distributed wrist turn under
the loaded hand with unchanged contact and free finger visibility.
