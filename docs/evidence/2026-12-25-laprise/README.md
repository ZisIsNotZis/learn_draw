# Which dark band belongs to the train? · 25 December

## Correct the premise before moving the lap

The [hand study](../2026-12-25-wrist/README.md) correctly located
two short dark runs at y780 but its colour test grouped the binding
and train. At x440 the teacher is #354667 and at x740 it is #334767.
The authored binding is #334767. Compare x440 at y840 (#28596f)
with the train (#29546a). Green exceeds red much more on the train.
Split the cool dark samples at both 26 and 32 levels of that difference.

Both tests classify x424–456 and 730–754 at y780 as trim-like.
At y800 and 820 a separate teal run starts around x755–756.
At y840 the knee section is teal until around x480, then navy.
These are colour families, not proof of actual garment construction.
Exposing more train at y780 would put the wrong colour on the
right, and the cream fold still lies beneath the left bank.
Keep the wrist, pose and all garment surfaces fixed.

## Follow the dye around the turn

At y780 in roundpad, the frontmost facing at x440 is cell (12,8)
and at x740 cell (13,56). Both belong to the free leaf. The seated
stripe at rows 2–4 can be hidden by this leaf. The previous
[connected stripe](../2026-12-25-unroll/README.md) ends its return
at the low loop. Continue it in two directions independently.

* Kneeweave carries the stripe across the knee on the bias. Its
  centre crosses one row per column before meeting the crease.
* Hipweave takes the stripe from the low turn to the lip with a smooth
  rise through four rows over half the remaining cloth.
* Wrapweave carries both extensions. All three retain the original
  three-row stripe width. Dye boundaries split the supporting
  triangles in material space, interpolating all three coordinates.

| Plate | Study | PNG SHA-256 prefix | Edge F1 | Colour distance |
|---|---|---|---|---|
|1191|roundpad|c13a31a7ec3c|.324|35.4|
|1199|kneeweave|42bfa7e1bf91|.325|35.6|
|1200|hipweave|4fa151a59d0c|.324|35.7|
|1201|wrapweave|8e3a28c3e24b|.325|35.8|

Last two columns are alarms. All children stay in the original
plane, preserve oriented area and cancel internal edges. Across
15 knee and 9 hip positions including neutral twice, all dyed
triangles remain connected by shared edges. Three samples on the
lower turn keep the navy, light blue, navy sequence and stay
visible. Only the facing, cream and teal fill paths change in the
compiled SVG. No line paths move. Subdivision also changes clipped
polygons behind the facing. The union of the two individual
difference footprints contains every changed sample in wrapweave.

## A stripe can close an opening without moving a fold

At x730 the seam passes the column three times at y774, 860 and
910. The crease passes once at y930. The free edge passes at
790, 860 and 922. In roundpad the thin rim marks the upper and
middle crossings separately. In hipweave the stripe covers the
interval between them.

| Native x730, y740–934 | Sustained navy runs at split 26 |
|---|---|
| Teacher | 780–793, 912–933 |
| Roundpad | 787–791, 858–861, 920–923 |
| Hipweave | 787–861, 920–923 |

The merger survives split 32. The teacher upper run then ends at
799. The knee extension also spreads widely, reaching from the
left limit of the probe at x380 through x444 at y780. The diagonal
cannot be treated as a constant-width line on the page.

Independent bundle readers 1200 and 1201 both saw a rounded loop
instead of sharp layered fabric. Their second flag begins at
(704,768) over the facing. Reader 1199 had a different second
flag (896,512) on sleeve and hair. The first and third are identical
to the control at (0,768) and (320,960), respectively cream over
teal skirt and rose over skirt. Neither identifies a sleeve seam
or a bow error.

At 2× in opposite orders, 1202 chose hipweave and roundpad for
both sides, finding an extra dark diagonal on the knee. 1203
tied kneeweave and hipweave on the left and chose wrapweave on
the right. On the right wrapweave shares the hipweave construction.
Whole reader 1204 tied all. Reader 1205 missed the last image,
so discard that comparison. Fresh reader 1206 tied roundpad and
hipweave first for the seated balance. No reliable whole gain.

Keep roundpad. Do not broaden the free-leaf dye. The unresolved
teal interval starts lower, next to the wrist. At y820 the teacher
has dark teal at x756–782 while roundpad shows x780–795. Test
whether the depth of the narrow pocket between the hanging and
returning cloth can expose the train there without splitting
the blue panel at x730. Keep the old binding and wrist as controls.
No whole approval or promotion.

## Replay

Run `bash docs/evidence/2026-12-25-laprise/replay.sh "$(mktemp -d)"`
from the worktree root. The reference stays outside each build.
All three new drafts passed 11 tests each and repeated native PNG comparison.
