# Which surface carries the cheek opening?

Rebase the [near ear](../2026-12-24-ringlet/README.md) onto
[softcoil](../2026-12-25-coil/README.md). Keep its shared jaw seam and
compare geometry alone. Run `bash docs/evidence/2026-12-25-ear/run.sh`
and repeat with `--dense`. No teacher, render, ink, colour scoring or gate.

At 32/−2 pair each visible ear sample with the first surface underneath.
All 4,805 dense pairs hit the **front** of the rear hair sheet. Its existing
reverse-side shade cannot explain the patch by itself. Save barycentric
coordinates on both surfaces. Follow the same material points through yaw
and roll, querying visibility separately with the ear present and absent.
The hair grid has fixed triangle order. Ear points follow their original
outline vertices. At the start each pair agrees to within 1e−7 frame units.

|yaw|roll|median separation|ear visible|hair visible without ear|visible hair outside ear|
|---:|---:|---:|---:|---:|---:|
|29|−2|0.57|4736|4394|0|
|32|−2|0|4805|4805|0|
|35|−2|0.55|4711|4677|314|
|29|1|1.78|4741|4778|919|
|32|1|2.13|4737|4772|1236|
|35|1|2.56|4728|4653|1526|
|29|4|4.20|4674|4797|2187|
|32|4|4.50|4658|4702|2468|
|35|4|4.88|4641|4597|2717|

Counts track only the original 4,805 pairs. Additional ear material emerges
as the curl moves. At 32/4 about half of the original hair samples would
show outside the ear. A fixed accent on the sheet would slide relative to
the jaw. This does not rule out a moving reflection or identify the teacher
from one view. Prefer the attached ear for a skin-shadow trial. Compare
against unchanged softcoil and isolate the rim stroke before adding details.

Two numerical checks mattered. Absolute projections in the existing overlap
helper reported a collision at a shared edge. Centring each separating axis
test on its own edge keeps both endpoints exactly at zero. No positive-area
coplanar overlap or transverse crossing remained in nine poses. Sampling
subtriangle centroids on slender triangles proved unstable (35/−2 gave
1/599 versus 164/2398 outside). Equal nominal spacing of 0.5 and 0.25 gave
79/1201 and 314/4805. Across all poses the two grids agree to within 0.3
percentage points on the outside fraction. These are point counts, not
projected areas after movement.
