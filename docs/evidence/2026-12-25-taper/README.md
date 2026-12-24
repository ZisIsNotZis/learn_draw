# The rear fall and the sleeve opening

A broad lock in the crop could mean too much hair, a misplaced curve or
a strand on the wrong side of the sleeve. In [stitch](../2026-12-25-unroll/README.md)
the rear sheet has already left the arm by the lower cuff. Its outer
edge is heading off the page. Narrowing it should widen the opening
there. Moving the separate guided lock in depth should change sleeve
exposure without closing that opening.

## Separate the three effects

* Fine halves the rear breadth smoothly after the branch. Keep the
  centre and normals. Sliver repeats this on the lowered centreline.
* Droop displaces the rear centre inward and down by 1.5 lock radii
  times squared progress after the fork. Use the derivative of the new
  path for section normals. At the old depth (sink) five triangle
  pairs cross the cuff lining at rest. As in the [earlier rear split](../2026-12-24-hairbanks/README.md),
  recede behind the lining. This couples depth to trajectory.
* Back takes the [gradual rearward route](../2026-12-24-lockdepth/README.md)
  for the guided lock. Hidden repeats it with droop's rear fall. All
  triangle data except guided lock depth hash identically within each
  pair. The midpoint still projects to (918.39,622.30) at 31 degrees.
  The cuff is a projected guide, with no implied physical contact.

| study | projected gap at lower cuff across 26–36° | interior light at y620 | F1 / distance |
|---|---|---|---|
| 1078 stitch | 46.93 to 57.82 | 935–971 | .330 / 39.2 |
| 1081 fine | 60.50 to 69.43 | 935–985 | .333 / 39.0 |
| 1082 back | same as stitch | 935–971 | .329 / 39.5 |
| 1083 droop | −6.80 to −6.48 | none | .332 / 38.3 |
| 1084 sliver | 5.52 to 6.63 | none | .326 / 38.5 |
| 1085 hidden | same as droop | none | .331 / 38.6 |

Signed gap measures the inner edge of the rear sheet minus the cuff's
outer edge one unit above its lower outside corner. Negative means
projected overlap. The static light column excludes runs reaching the
frame edge. It requires at least four pixels above 190 in each channel
with spread below 16 or 26. Both agree here. In sliver a geometric gap
can survive without a clear light run after ink. The teacher has no
such interior run at y595 or 620. Outer light begins near 957 and 983,
respectively, against 957 and 963 in droop. At y645 the teacher still
shows a separate dark interruption between two light runs. Droop's
outer light is continuous from 970.

Every integer turn from 26 to 36 clears the moving upper-body transverse
intersection and guided lock coplanar checks. The outer arm mark has
one visible run. Minimum sampled clearance after pen widths is 3.26.
At rest subtracting the guided lock restores 5545.69 square units of
sleeve and 117.08 of cuff in all forward studies. It restores neither
in back and hidden. Arm and palm losses round to zero in all six.

## Why keep two controls

Five independent report reads still flag blunt hair, pose and clothing.
In hidden the crop at (800,416) includes 10,355 sleeve units, consistent
with the complaint about an oversized puff. The hair/cuff crops begin
at (864,544) in fine, (896,544) in back and (864,480) in sliver.
Droop's (544,544) shows the opposite sleeve and bow over the bodice.
The common (0,736) and (288,896) windows cover cream fold with train
and train under lights. Hat and bow identifications there are unreliable.

Fresh reversed comparisons at 2× split between droop and sliver for
width and fall (1081/1083/1078/1084 and reverse). One incomplete read
was replaced. Both depth readers preferred hidden for the open sleeve
(1082/1083/1085/1078 and reverse). Whole reads (1084/1078/1085/1083
and reverse) gave one slight hidden preference and one grouping hidden
with stitch and sliver. The sleeve exists in every study. Differences
in its perceived size are consistent with occlusion. The torso, face
and seated gesture still draw objections. No whole gate or promotion.

At y465, B−R above 25 or 35 and B above G give a teacher run from
856 to 910–911. Droop has 843–907, hidden only 896–907 in this region.
At y505 the teacher splits into 864–878 and 890–917, droop retains
863–905, hidden loses both. Colour alone cannot identify strands.
Keep droop for cuff overlap and hidden for exposed sleeve. Test a
shared front root separating into two tapered ends above the cuff,
without threading hair through the puff. Keep shortloop for the whole.

## Replay

All five passed 11 tests apiece (192–198 seconds per suite).
Five fresh builds and reused stitch each have 22,695 faces. Every pair
of native checks on the new builds matched byte for byte. Build in
empty directories without the reference and compare externally.

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/taper.XXXXXX")
o=docs/evidence/2026-12-25-taper
for v in stitch fine back droop sliver hidden; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
done
bash "$o/probe.sh" "$r"
bash "$o/pairs.sh" "$r" "$r/read"
```
