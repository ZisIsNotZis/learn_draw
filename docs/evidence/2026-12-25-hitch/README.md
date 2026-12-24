# Where the binding climbs the seated thigh

The [previous gap study](../2026-12-25-azure/README.md) placed the arm
beside the skirt, but the pale facing began too low to appear alongside
it. Can the seam rise without costing the lower loop or the space at
the wrist? Keep recede as the silhouette control and tuck as the raised
seam control. Shortloop remains the whole-figure control.

## Two different ways of lifting the cloth

First shorten the apron above the ridge by a quadratic in the remaining
distance to the ridge. Lift carries the original facing width and feed
releases the gathered length into it. Both change where the cloth rests
in depth. Both produce three transverse self-crossings of the facing at
rest. The forearm also crosses the facing at 26° chest yaw (seven and
eleven triangle pairs). Neither was rendered.

Instead raise the already seated material along the side. With t running
from belt to hip and w from waist axis to outer hip, the fractional rise
is 0.30 w × 27 t²(1−t)/4. Saddle carries the train with it. Tuck leaves
the train on the thigh. Flare uses a shallower 0.75 w t(1−t) on the
apron and facing only. Its peak is halfway down instead of two thirds.
At fixed x, the derivative of the new downward position with respect to
the old stays at least .325 for the cubic and .25 for the quadratic.
That continuous bound alone cannot certify the triangulated surface.

Across nine hip positions the three trials retain every x and depth
on the apron, facing and train. The first 42 facing columns through the
bottom of the loop are identical in all coordinates (630 vertices per
pose). So are the arm and hand. The facing shares the sewn row with the
apron. No reversed apron triangles on the loaded flank or transverse
cloth crossings in the tested strip. The wrist and grasp checks pass,
as do 19 arm configurations and the 15-position knee pleat checks.
These are separate sweeps, not a Cartesian product of all poses.

## Exposure and shape are different tests

|Study|First exposed facing row at x775|Pale run after ink|Teal gap width at y740|Last connected teal row|F1 / distance / coverage|Native PNG SHA-256 prefix|
|---|---:|---|---:|---:|---|---|
|Teacher|unknown|755–802|48|769|—|—|
|1044 recede|789|797–828|47|779|.325 / 39.5 / .735|f4fd5ff12ce9662f|
|1047 saddle|762|771–828|20|767|.324 / 39.4 / .737|3089208da4804d13|
|1048 tuck|762|771–828|20|779|.325 / 39.4 / .737|06acefa68a02678a|
|1049 flare|775|785–828|24|779|.325 / 39.5 / .735|5d05a5c71763ffbb|

The SVG column uses pixel centres before ink. The old teacher diagnostic
required G−R above 30 or 40. It misses the draft lining altogether
(RGB 168/196/212). At 15 and 20 both frames can be sampled. All four
cutoffs give the same teacher interval here. The dark trim accounts for
part of the delay from visible fill to pale colour. Colour is evidence
of a run, never proof of material identity.

The connected field uses ±15 per channel from each frame's (790,700).
Saddle appears to close at nearly the teacher's height but leaves much
less space above. Its projected cloth overlaps the forearm for 35 rows,
then separates again for 15 before the wrist. In tuck and flare the
corresponding counts are 37 and five, as in recede. The connected field
misses a detached opening. Do not choose a support by its endpoint.

## Blind reads

Three provisional report-only Luna reads (1047–49) still found a stiff
upright pose and blunt hair. The three enlarged windows are byte-identical
to recede. The square at (896,544) includes hair, sleeve, cuff and arm.
The other two at (0,736) and (288,896) cover cream fold and train, then
train under lights. They cannot establish a shoulder, hat or bow defect.
All squares span 128 units. Only clothing paths changed. The native
differences lie within [509,821) × [710,832).

Fresh pairs saw the table order and its reverse with the teacher left.
At 2× one reader preferred saddle with tuck effectively tied, the other
slightly preferred recede. Both still saw an inflated oval and sparse
folds. Both whole readers tied all four. No whole gate passed.

## Why not just pin the side?

Pin weights the lift by a material station peaking four fifths up the
rising branch and running out at the side seam. It keeps the outer edge
attached but flips 96 apron triangles at rest and 72–109 across hip
positions. Arch uses the same profile in projected horizontal distance,
running out halfway from hip to pelvis back. It passes at rest but
reverses one to five triangles in four displaced poses. Both pass the
transverse crossing and arm checks. Neither was rendered. A projected
fold can be intentional, but these reversals occur on the smooth panel
without a designed return.

With fixed horizontal coordinates, twice the signed area of each
apron triangle is linear in the three heights. If A and B are the
original and proposed signed areas and B < A, the first flat triangle
occurs at the minimum A/(A−B). Across the nine poses this fraction is
0.423–0.553 for pin, 0.463–1.333 for arch and 1.230–1.506 for tuck.
Arch at nominal pose allows 1.258. Its limiting triangle in the
displaced case (−8,+8) is centred near (813.6,787.9) before the rise.
These bounds concern the apron and its two gathered strips only.

Simply attenuating the two pinned profiles across all poses would lose
more than half their intended rise. Test redirecting the panel rows
between belt, high turn and side seam while keeping the side contour
on its thigh support. Check whether the dark binding can crest inside
the silhouette before its last section descends alongside the arm.

## Replay

The three fresh isolated builds had 23,501 faces, no missing objects
or undeclared parts and 11 passing tests each (201, 195 and 202 s).
Each pair of checks gave identical native PNG bytes. Metrics are alarms
only. The recorded run reused recede and checked isolated source probes
against the rebuilt modules. From the worktree root:

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/turn.XXXXXX")
o=docs/evidence/2026-12-25-hitch
i=docs/evidence/2026-12-25-azure
for v in recede saddle tuck flare; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
  .venv/bin/python -B "$i/gap.py" "$r/$v"
done
bash "$o/probe.sh" "$r"
bash "$i/pair.sh" "$r" "$r/read" hitch
.venv/bin/python -B "$o/section.py" "$r"
```
