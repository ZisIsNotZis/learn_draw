# The roll over the near knee · 24 December

The navy edge in the reference climbs over a rounded lining, dips near
the load and gives way to a pale slope back to the belt. The previous
fanseat puts the far cream facing on top at every sampled column.
Separate two ideas before deciding how much ink belongs there.

* lapdip lets the cloth sag over the loaded knee. Support falls to zero
  laterally at the distance from knee to belt. It fades down the train.
* kneeroll curls the free leaf of the lining forward and toward the far
  knee. The sewn edge, first leaf and turnaround remain on the old mesh.
* saddleroll does both. The visible upper edge changes owner by depth.

## Follow the exposed boundary

Uppermost visible skirt fills in image coordinates, before stroke width.
C is the far cream facing. U is the returning underside.

|Variant|x405|x445|x480|x500|x520|
|---|---|---|---|---|---|
|fanseat|C771|C763|C760|C756|C746|
|lapdip|C778|C778|C777|C772|C760|
|kneeroll|U757|U742|U757|C756|C746|
|saddleroll|U767|U758|U773|C772|C760|

The hollow alone levels the upper edge. The roll alone lifts it
high above the knee. Combining them gives a rise, a dip and a second
rise with distinct owners. The teacher turns farther left and the dip
is deeper. The load also carries the transverse crease junction down
from (480,822.1) to (480,829.1). The junction remains visible and
connected. Its height is a real cost of the new drape.

Both reverse-order comparisons saw the support. One chose kneeroll
and ranked lapdip last, the other chose lapdip and grouped kneeroll
with the control at the bottom. The second reader mentioned a shoulder
in a crop beginning at y625, outside the shoulder area. Two isolated
saddleroll readers saw sitting or bent legs. One allowed suspension.
Neither could locate a firm support point. Keep saddleroll as a
construction study, without claiming agreement on appearance.

## Binding as material

At x430 the teacher's upper navy run spans y771–784. In saddleroll
only y758–760 meets the same colour test. The stroke width is 3.5
throughout. The [earlier ink study](../2026-12-24-returnlight/README.md)
showed how uniform wide strokes can consume the lining in a tight turn.
Here the navy dye occupies one or two of the six rows on the returning
leaf. Screen width follows the actual projection. No new line or
geometry is added.

One row (lipweave) colours 128 triangles, two (deepweave) 256.
At x430 the dark runs become y758–778 and y758–795. At x475
the single row seems to disappear. Intersect the actual exported
paths before inferring a missing seam.

|Column|Single row|Two rows|Cool screen field|
|---|---|---|---|
|430|759.7–779.6|759.7–795.9|673.6–739.1|
|475|769.8–780.6|769.8–792.2|632.8–780.9|
|480|772.8–782.7|772.8–793.2|633.9–782.1|

At x475 the screen covers the whole first row. At y780 the single
row renders RGB (184,180,220). At y784 it has already ended while
the double row still shows (41,53,77). The apparent width confounds
projection and illumination. At x430 both dyed variants start too high.

Two opposite orders of the lap comparison produced one tie and one
preference against deepweave. Both readers misplaced the lap at the
shoulder. On doubling the detail, one chose saddleroll and one
deepweave. The latter called lipweave wider, contrary to both the
material and the x430 section. Keep neither dye change as a default.

Five new whole reviews still see a stiff arm, boxy layered torso,
simplified hair and uncertain support. Heavy trim remains a concern
in the dyed pair. Check crop origins before adopting object labels.
(960,576) includes hair, arm and cuff. (0,768) covers cream folds
and train despite shoulder, collar or hat readings. (512,832) covers
front apron, lining and train. Deepweave instead samples (704,768)
near the hand and hip, including the thick binding.

## Reproduce

Run `bash docs/evidence/2026-12-24-saddle/review.sh` from the root.
Compare the two checks bytewise and verify both pane layouts.
Each new isolated build passed 11 tests. Alarms only, in build order.

|Study|PNG SHA-256 prefix|Edge F1|Colour distance|Test seconds|
|---|---|---|---|---|
|fanseat control|4f8ca4730608|.324|39.9|reused|
|lapdip|af16683a6682|.322|39.9|190.0|
|kneeroll|404be34e30f9|.325|39.7|189.0|
|saddleroll|d38cd098d0eb|.320|39.8|195.0|
|lipweave|bbbaa032acde|.322|40.1|175.8|
|deepweave|d3c0174eab30|.321|40.4|180.1|

Across all six, 33 lateral support samples preserve facing and the
visible crease junction. Fifteen knee offsets including elevation
(five repeated lateral poses) keep all 65 seam vertices joined
within 1e-8 and the lip visible in one run against the lower meshes.
The lining turns back by design. Nine hip positions preserve arm
contact results. The dye variants preserve geometry fingerprints.
No tested transverse penetration or lining self-crossing in the
nominal pose. Exact tangencies and other poses remain unproved.

## Does the boundary follow the leg?

Re-use the 15 poses from roll.py. In motion.py take the top intersection
of each projected triangle with each vertical. The train and facing
share some edges, so break height ties by camera depth. Taking the
first triangle instead incorrectly returned teal at x500 and x520,
where the nominal exported fills show cream at y772.0 and 759.6.
Sample x390 to just below 551 every quarter unit and repeat at 1/16.
All reported coordinates agree within a quarter unit between resolutions.
The three binding variants give identical tables. Columns after dx, dy
are crest x/y, hollow x/y, drop, left/right/centre of the crest within
half a unit of the highest point, then first facing x.

|Knee offset in image|Crest centre x|Highest x|Hollow x|Drop|
|---|---:|---:|---:|---:|
|−12,0|435.63|436.88|475.94|17.76|
|0,0|441.53|445.19|485.69|17.86|
|12,0|446.19|452.69|496.44|19.09|
|12,8|445.19|439.13|495.94|19.08|

One lining-to-facing transition every time, within one sample of the
hollow. The hollow follows 20.5 of the 24 units of lateral knee travel
at fixed height. The crest broadens. Lowering the rightmost knee makes
the peak jump left 13.56 units, but the centre of its near-flat top
shifts only one. The jump persists at finer resolution. A solitary
highest vertex is a poor proxy for the load.

In exposure.py follow station 13 of the one-row binding, at the free
edge nearest the original x475 section. Test 40 equal intervals at
their midpoints against all lower triangles and the actual cool rim.
All 40 remain visible in every pose. With no lateral offset, 40, 37,
then 15 lie inside the fixed light as the knee descends. This measures
field coverage, not colour perception. The slanting thread crosses
the light boundary even though the fixed x475 vertical is fully
covered in the neutral pose. Neither a missing seam nor extra dye
is needed to explain a change in blue width.

Two fresh readers saw only the native saddleroll draft. Two others
saw only the original. All were asked what the person was doing,
where weight falls and what shapes support or limit the inference.
Both pairs placed weight near the hips and saw sitting, with one
draft reader allowing suspension. Neither pair identified the seat.
Both original readers allowed possible hand support. The draft arm
looked hanging. One original reader thought the hand cropped, which
does not establish a frame crossing. Do not invent a chair or visible
legs to resolve an ambiguity also present in the teacher.

## Whole figure gate · saddleroll

Bundle p938, native draft SHA-256
`d38cd098d0eb0e776991704daa54dd5daa275062e460ecd281193044b32431eb`,
teacher image.jpg and side-by-side.png. No new rendering. Recheck
the seed with ../2026-12-24-axis/sample.py. The first dispatch failed
the sight protocol. r946a did not locate the salmon return before
scoring. r946b tested connectivity on the draft. Discard both vectors.

Retain one observation from the failed dispatch. The first reader
initially called x790–875, y625–910 a leg and withdrew that on
inspection. anatomy.py locates the near arm at x794–932 y624–837,
palm at x794–863 y834–878 and fingers ending by y902. In the neutral
pose palm removal reveals 376.56 square units of cloth. Removing
cloth reveals 137.96 of the index. This confirms overlap, not pressure.

Two new readers independently reported the original RGB 127 204 191
and x717 at both tolerances (115772 and 122053 pixels), a seated
blue-haired figure turning left, and the pink sawtooth fold at roughly
x202–414 y610–1000 and x205–430 y625–1024. Both used the same bundle.

|Reader|Identity|Body|Silhouette|Features|Overlap|Style|
|---|---:|---:|---:|---:|---:|---:|
|r947a|3|5|5|3|5|3|
|r947b|4|4|5|4|5|3|
|Mean|3.5|4.5|5|3.5|5|3|

No contested axis. The first reader would restore the downcast look
and found the nose too faint. The second allowed the expression for
identity but found the middle distance reduced, especially the skirt,
ribbon tails and field turns. Both saw the hand overlap and an
intentional silhouette. Different readers from pinroll and several
intervening changes preclude attributing the score difference to the
knee. Identity, features and style fall short. Keep the baseline.
