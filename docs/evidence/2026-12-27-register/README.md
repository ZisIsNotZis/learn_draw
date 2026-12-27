# Under the binding · 27 December 2026

23 reuses [fork](../2026-12-26-fork/README.md) 89. 79 reuses
[shelter](../2026-12-26-shelter/README.md) 34. Reading successive
sections of the teacher against 23 shows a coherent discrepancy.
The blue hair goes directly to the dark felt at the top but 23
has a second wedge of teal on the right. Lower down the same
side of the hair repeatedly ends inside the teacher's contour.

| Row | Teacher end of blue, approx. | 23 before ink | Next material in 23 |
|---|---:|---:|---|
|120|700|674|41 units of brim before binding|
|160|768|759|21 units of brim|
|200|826|819|18 units of brim|
|240|879|858|29 units of brim|
|280|900|879|underside|
|320|908|887|underside|
|440|907|876|sleeve|

Run profile.py with native check PNGs. Columns are teal, blue,
dark, warm light. Intervals are half-open, more than four samples.
A class may contain multiple objects. banks.py on repeat.svg
identifies the depth winners. At row 240 the outer bank belongs
to the bangs, at 280 the temple, at 440 the lock riding the cuff.
Rotating the disk would change the well-constrained left tip and
frame intersections established in [brim](../2026-12-16-brim/README.md).
Keep its radius, head radius and torso supports fixed.

## A coordinated silhouette

56 projects ten angular stations from the underside ring into
the fringe plane. This is registration in projection, not welded
3D contact. The bank leaves the brim at the near temple, clears
the ear and bends toward the moving sleeve. Narrow and turn in
the distant cheek lock. The nearer strand bows farther out on
its way to the fixed cuff station. Keep 79's lifted chin, eye
action and cheek curl. Carry over the [bias](../2026-12-27-bias/README.md)
study's cloth construction. Bring the shadow and light of the
hair closer together, cool the lining, unify the felt, reduce
line weight across the figure while retaining lash and structural
trim. Whole design comparison, no single-cause attribution.

A first fold based only on the turning brim crossed its own inner
bank four times at 32° roll and 75° tilt. Move the two handles
toward the outer fall, with the inner return guided by the cheek.
rim.py checks both outlines, ten projected knots and transverse
hat intersections in nine hat poses. Maximum registration error
below 1e−8. Separate preflight includes 27 head poses, nine
eye exposures, eleven cuff turns and nine hip/torso combinations.
The sweeps are discrete and independent.

Run bash docs/evidence/2026-12-27-register/replay.sh /tmp/new-register
from the root using a fresh destination. Development runs the
proofs before the isolated build and compares the figure sources.

## Where the discrepancy went

The 120/160/200 sections now pass straight to binding at x726,
790 and 845. At 240/280/320 blue ends at x887/902/908. The new
cheek framing keeps the near opening and lash exposure of 79.
At 440 the foreground strand ends at x886 with sleeve to x890.
At 480 it ends at x899 with sleeve to x916. The lower wedge survives.
The crest has closed the gap but its top runs too far right.

Run welt.py on image.jpg. The former brim solution puts the upper
edge of the underside consistently too far right at 14 rows from
100 to 360. Re-expressing those observations in the old hat frame
yields a nearly constant transverse departure of +9.9 to +11.8
over longitudinal stations −.40 to +.77 radii. On the lower right
the departure is negative. The two banks move toward each other.
A rigid translation cannot explain that sign change.

A diagnostic OpenCV ellipse fit on the upper binding transition,
left underside and lower right bank gives centre (723,252),
radius 348, roll 32.8° and tilt 73.1°. Taking every second or third
upper sample gives similar values. This fit's maximum x is 1020.7.
It misses even a sampled lower point at x1022, and the teacher
still has teal at x1023 y400–455. The arc samples are approximate
colour transitions and the fit is unconstrained. This does not
disprove every ellipse. Compare constrained chord widths against
a flexible outer ring before adopting any new hat dimensions.

11 tests in 172.847 s. Independent SVG, normalised report and check
PNG match on repetition. 56 a4db3fb55bf9, edge F1 .353, distance
30.8. 23 .350/32.6 and 79 .345/33.0. Alarms only.

Pin the left tangent near (430,70) and the right chord ends at
y395 and 462. For normalised x coordinate u going from −1 to
0 between them, the midpoint is linear and squared half-width
is (1+u)(h²+qu), with h the normalised right half-width. Fit
q from the squared departures about this centre. Upper vertical
residuals stay within 4.5, but the lower left and lower right
miss by up to +21 and −18 respectively. Two perturbations of
the pinned landmarks retain those opposing signs. Test bending
of the outer bank before changing the head ruler.

## Reading

A saw 56/79/23, B saw the reverse. Both calibrated 127/204/191,
x717 twice, seated high right head and coral lower shard. Both
named blue, navy, mint, cream, pink and peach. They located the
near hand near x800–855 y835–890, covering the actual finger bank
at x833–851 y875. The far arm under the bow remains uncertain.
A preferred 79 for hair continuity, B preferred 23 for the face.
B saw fewer clothing lines in 56 despite the added bias strokes.
The lighter pen is a confound. Run scripts/portrait_scores.py
on checklists.txt. All three **4/4.5/5/3.5/4.5/2.5**. No disputes
of two points. Neither found the shy expression.

Free read saw a quiet, uncertain seated figure with head dipped
and a hanging arm. Comparison flagged weak sparkle, lost folds,
shoulder wedge and tangled bow. The shoulder pane (896,448)
includes the remaining sleeve by y480. Pane (576,576) spans
the cuff, bow and shirt. At (0,768) the green gap is outside the
opaque skirt at y790, where the first cream fold starts at x114.
No promotion. Keep registration as a construction tool. An isolated
hat variant cannot address the main complaints. Compare the whole
skirt envelope and arm-to-lap grouping before another panel.
