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
