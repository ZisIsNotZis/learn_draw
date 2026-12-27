# Load across a seam · 27 December 2026

37 reuses [fork](../2026-12-26-fork/README.md) 89. Nearly parallel
chords in [shelter](../2026-12-26-shelter/README.md) do not establish
a pose error. [Rake](../2026-12-26-rake/README.md) found about 15–17°
from visible shoulder midpoint to belt in the teacher, 16.1° between
draft supports. Even visible outlines constrain a stronger turn.
Run sections.py with check PNGs. At y670 the teal gap runs x763–878
on the teacher and 764–880 on 37. At y750 it closes to 795–824
and 801–826. The hand, head, seat and shoulder supports stay fixed.

What crosses the gap differs. A boundary at x843 on teacher row 700
ends against the arm. A long crease separates pale cloth intervals
around x623,589,556,524 on rows 800,820,840,860. In 37 there is
no such line across the apron and facing. The short pull ends near
(497,792). This is a plausible missing cue for the loaded thigh even
if the skeleton is correct.

94 restores the [paired wing hypothesis](../2026-12-24-sash/README.md)
with the near bank lifted under the ribs. Its identity remains
uncertain. Keep a continuous hollow across the waist. Add the side
crease below the sleeve. A shallow fold over the raised knee changes
direction at a cloth knot. The long bias runs from beside the short
tuck to a shared knot halfway between knee and long gather. Continue
over the facing to the binding. Release pressure on the free ends.

## Reusable construction

pull_course lifts a projected chord onto a connected triangle strip.
Choose two material knots. Intersect the plane through their chord
parallel to the viewing direction with each face. Evaluate shared
edge intersections in the same order. Walk forward from the first
knot through matching 3D endpoints. The renderer decides visibility
independently. A second surface projecting onto the same line never
inherits its ink. This assumes a unique monotone route with matching
edge subdivisions. A gap or branching continuation raises an error.
Use intermediate knots where tension changes direction. This draws
a crease on an existing support, without changing its volume.

Run bash docs/evidence/2026-12-27-bias/replay.sh /tmp/new-bias from
the root using a fresh destination. proof.py checks winding, root,
depth separation, visibility of both wings and fold lines, pressure
sample counts and exact continuity at the seam. Three chest turns
cross three hip offsets. Preflight minimum conservative wing depth
margin .03328. All four new pull sections have one visible run each.

## Reproduction and panel

11 tests in 192.020 s. The isolated figure matches preflight.
SVG and normalised build report repeat without the teacher.
Two native checks match f9fb45aa4f8c. Breakage alarms 37 .350/32.6,
94 .356/32.7. The internal boundary now interrupts the teal run
at x839–841 on y700. The new diagonal on the apron cuts pale runs
at x622–623, 595–596 and 567–568 on rows 800,820,840. It reaches
the facing at (565,843) and ends at (530,858).

Both scorers calibrated at RGB 127/204/191 with x717 at both
tolerances, upper right head, seated figure and lower coral shard.
Both listed blue, mint, navy, pink and cream. A read 94 first,
called it a tie, corrected B5/B6 to pass/fail. B read 37 first,
confirmed C3 passes because the visible arm connects even though
B2 fails, and preferred 37 for shirt and seam details.

Audit the latter claim. Only the waist wing fill, its outline and
skirt pull 7 changed or disappeared among existing SVG paths.
Eight paths were added including the wing turns and shirt side pull.
Native differences fit x496–841 y574–858. The box [625,720) ×
[590,700) has zero changed pixels. Shirt panels remain present.
Both identified the near hand. A again followed the distant sleeve
toward the shirt at (660,650), where neither plate has arm skin.
The [teacher readings](../2026-12-26-shelter/README.md) also show
uncertainty here. Neither scorer found the downcast expression.

Third reader calibrated identically and accepted wave placement,
scale and palette but found sparse mid-frame detail. Median F on
94 is 4. Run scripts/portrait_scores.py on checklists.txt. Both
3.5/4/5/4/4.5 on A–E. F 4.5 for 37 and 4 for 94.

First look saw a seated or reclining figure, quiet and uncertain,
one arm hanging. Comparison flagged the angular skirt, large hat,
stiff fringe and weak lash. The three panes cover shoulder and
hair (896,448), fringe and eye (704,192), ribbon and cuff (576,576).
None tests the new long line. No promotion. Keep the connected
course method for tension on other garments. The next study needs
a wider change than individual crease or eye edits. Compare entire
visible contours in fixed head and body frames, including where a
contour passes between owners. Test a coordinated silhouette before
spending another full panel on finishing.
