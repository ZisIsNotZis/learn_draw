# Where does a gathering line belong? · 25 December

[Removing the loose fronts](../2026-12-25-globe/README.md) revealed
large parts of six marks on the fitted shirt. Removing the bow alone
did nothing. In the teacher, the pale edge beside the opening steps
in and out before dropping over the belt. A short line falls away
from the placket on the near side. Test a compression fold in the
outer cloth before adding ink. The exact cut of the garment is unknown.

## Two changes with separate controls

* glintseat retains the [earlier construction](../2026-12-24-blousing/README.md).
  Each loose panel leaves the fitted shirt three quarters down its
  length. The middle station turns forward and the hem falls over
  the belt. The two sides have different widths and amounts of slack.
* bankfront gathers each panel at the opening. Two rolls stand forward
  on opposite sides of a sloping valley. Their lateral displacement
  falls quadratically toward the side. Half the extra drop is taken
  up in the rolls. This is a drape hypothesis, not cloth simulation.
* dartfront adds a fine line along the inner portion of each valley.
  Interpolate the tip in material distance along the row, including
  when the number of seam knots changes. All underlying fills and
  the other strokes are identical to bankfront.

The near hem's lowest sampled vertex rises from y707.37 to 699.65
and the far one from 687.44 to 684.61. Both remain over the belt.
Their horizontal extents are unchanged, x662–692 and x627–644.
The inner shirt keeps all six marks. The near tuck now shows 34.9
of 114.1 units, down from 37.7. The upper pinches lose 2.3 and 5.6
units. The front fold has its own direction independent of these
partly hidden lines.

## Structure and ink checks

At 26°, 31°, 36° and the three integral seam transitions the sewn
edge stays on the shirt, the sampled triangles face forward and
no transverse crossings were found against other scene surfaces.
Minimum depth clearance above the belt at 31° is .01765 far and
.01545 near. Material samples across the three knot changes move
by less than .004 for a .002° turn. No claim about exact tangencies.

At each integer angle from 26° through 36° both new marks lie on
the valley row and remain visible throughout. The placket centre
remains one run. channel.py estimates available horizontal stripe
width before antialiasing by intersecting a nominal 9.5-unit band
with the interval between both panels at quarter-row spacing.
The tightest nominal section is about 8.79 at y653.5, and 8.62
at 36°. This estimate ignores the slope of the stroke and rim ink.

The form change affects [614,754) × [607,708) in the native
render. The ink change affects [639,689) × [645,659). All 20
probes from the [waist study](../2026-12-24-sash/README.md) are
unchanged. The teacher's teal return is already present at (800,650)
where all three trials still show lighter green. At (800,700) the
colours are similar. Changing the fronts cannot resolve the origin
of that return.

## Does this turn the figure?

Two whole readers, one per new draft, still found an upright,
boxy blouse, stiff arm, broad skirt mass and simplified expression.
The automatic regions start at (960,576), (0,768) and (512,832),
covering hair and cuff, cream and train, then apron and lining.
None samples the new strokes. Both readers of opposite-order
native torso comparisons tied all three versions. One saw some
lean, both saw simplified structure.

At triple size one reader chose bankfront, one tied it with the
control. Both read fingers or gloves around the dark vertical strip.
The crop ends at y735. The near hand begins around y834 and fingers
at y871. The far arm at x583–616 does not reach the two panels.
The vertical strip is the placket. Neither a wider grey belt reported
in dartfront nor a different hem shape is supported by the comparison
against bankfront. Retain bankfront for the gathered contour. There
is no evidence that both short strokes help. Stop adding waist lines.

## Check the whole side before changing lean

edge.py follows the first sustained teal run to the right of x710
below the near sleeve. This measures a colour boundary. side.py
independently follows the actual right rail of the blouse.

|Row|Original teal begins|bankfront teal begins|
|---|---:|---:|
|610|786|788|
|630|776|780|
|650|766|771|
|670|763|762|
|680|761|758|
|690|752|754|

From y610 to 650 the teacher edge moves left 20 units, then only
five by y680. The study moves 17 then 13. The shirt rail runs from
(785.1,614.8) to (751.0,692.0) with little change of slope. In the
teacher a short line enters the side contour above the belt. Check
whether the cloth returns toward the waist there while the upper
blouse still pulls toward the sleeve. A teal run alone does not
distinguish a field from a sash.

## Replay

Run `bash docs/evidence/2026-12-25-dart/review.sh`. Both new builds
passed 11 tests and two identical native renders each. Fresh source
replays matched. Both comparison sizes matched their native sources.
Metrics are breakage alarms. No whole pass or change of best.

|Study|Bundle|PNG SHA-256 prefix|Edge F1|Distance|Test seconds|
|---|---|---|---:|---:|---:|
|glintseat|p963|4c0811dfdb44|.316|39.7|reused|
|bankfront|p966|34300de4a6a6|.318|39.7|186.4|
|dartfront|p967|b333003b4a11|.318|39.7|184.2|
