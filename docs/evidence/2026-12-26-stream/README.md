# Where the outer strand leaves the fall · 26 December 2026

The [lower bend](../2026-12-26-wind/README.md) closed the space
beside the cuff too soon. Its upper fork ends before the cuff.
A different branch already exists on the lit edge of the rear
sheet. It encloses a gap of sky and then rejoins the body at
station 18 of 24. Can it blow free while the body keeps falling?

Use its last attached section for the origin, normal, depth and
width. Keep the length at 2.6 rear lock radii and turn through
86% of the angle from the horizontal. Both newly free edges carry
hair ink. Gravity and wind here are drawing constraints on the
curve, not a physical simulation.

|plate|construction|gap at y640.5|edge F1|colour distance|native SHA256 prefix|
|---|---|---:|---:|---:|---|
|1281|drawknee reused|0|.345|33.8|d7645641e29c|
|1301|freerim, constant curvature|5.43|.345|33.8|684449a8b739|
|1302|liftrim, turn concentrated near the root|12.78|.344|33.8|e44961f68ecc|
|1303|earlyrim, same law from station 17|outside|.342|33.9|795e0e32a76d|

The constant turn integrates analytically in six steps. The cubic
angular release uses midpoint integration with three steps per
remaining station. Sampling density also changes. Earlyrim turns
while the previous window is still open. The other two branches
touch the body at a point before separating again. The new rim
inherits the preceding rim's whole edge in all cases.

## What moved

The only changed fill is the outer rim. Three strokes change when
both banks become free. The image difference against the original
extends up to y458, above the release, because extending a stroke
can also affect rasterization of its retained portion. The sampled
grids through the launch are identical, as are the complete rear
body, shade and foreground hair grids. In eleven chest turns per
version the moving arm and cuff clear the hair, and the original
guide and root are preserved. The arm and hand lose no area to
the underlock. Chest rotation alone does not move the rear branch.

The additional probe varies turn fraction (.70, .86, .98) and
length in radii (2.2, 2.6, 3.0) at rest. For each new construction
the eight additional combinations and eleven chest turns pass
winding and transverse intersection checks. Since the two banks
are coplanar, compare their horizontal ordering just above and
below each vertex height along the lower parting as well. No
reversal was found. Liftrim's gap at y640.5 ranges from 8.79
to 20.11. Earlyrim sometimes leaves the frame above this row.

## Three distances

Single-image readers saw narrow parallel locks, an upright pose
and simplified cloth. The three squares start at (896,512),
(960,640) and (960,704), first two reversed for freerim. The
owner windows include sleeve and cuff at the shoulder, rear hair
and arm below. The bottom window contains no lifted rim in liftrim.
The unchanged front strand still runs toward the lower right.

Both whole comparisons tied all four. At twice native size over
(810,460,214,416) one tied all and the other excluded only earlyrim.
At four times over (884,555,140,165) one preferred freerim with
liftrim close and the other chose liftrim. The constant turn still
shows a third blue run from x984–1001 at y660. The teacher and
liftrim show two. Earlyrim has lost its outer run by y640. Keep
liftrim as a local study and drawknee for the whole control.

## Two different openings

At y640 liftrim shows blue at x924–962 and 973–997, the teacher
at 969–974 and 986–1005. The small break between blues is close
in width. The larger mint interval **before** both runs is missing.
Teacher mint spans 922–966, liftrim 919–923. At y640.5 the swell
ends at x943.7 and the rear body including shade spans 928.8–961.8.
Even removing the body would not carry this field to x966.
Conversely, extending the field alone would leave that body over
the mint. At y660 the teacher interval ends at x976 and the field
itself ends at 953.2. At y715 the corresponding ends are 998
and 982.8. The projected arm ends at x918.3 at y640.5. Changing
the arm or just the free strand cannot supply the missing space.
Test a later descent of the swell and a narrower, outward turn
of the main rear sheet independently. Preserve the cuff guide.

## Replay

From the root run `bash docs/evidence/2026-12-26-stream/replay.sh /tmp/stream-fresh`
with a new destination. Each isolated new build passed 11 tests
(201–207 seconds per suite), two external checks with identical
native PNGs and an independent reference-free rebuild. SVG bytes
and reports after their two path lines matched.

## Whole score for 1302

Both readers identified the seated figure at right, head high and
coral shard across the lap, measured RGB (127,204,191) at (100,420)
and found x717 for the largest component at both tolerances.

|reader|A–F counts|A–F anchors|
|---|---|---|
|62a|4/4 5/6 5/5 4/5 5/6 4/6|4 4 4 3 4 3|
|62b|4/4 5/6 5/5 4/5 5/6 4/6|4 4 4 3 4 3|

62a removed the expression deduction and confirmed all five C
items. 62b corrected B to five passes and on recheck accepted eye
alignment but missed the nose. Four D checks map to 3 despite the
reported 4. The similar totals hide a disagreement. 62a missed
the hand crossing and 62b missed the brim passing behind the skull.
Both questioned the large head, field shape and mid-frame detail,
and prioritised the seated lap. D and F remain below the gate.
No change of baseline.
