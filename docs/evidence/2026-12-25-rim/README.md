# Where the eyelids meet

The [lid study](../2026-12-25-lids/README.md) left a round impression
even after the upper lashes descended. In arch, the ends of the lash
and the equator of the sclera are different points. At the default
pose their distances on the far eye are 6.57 toward the nose and 6.03
toward the temple. On the near eye they are 14.38 and zero. These are
landmark separations. The skin is continuous, so they are not holes.

## Construct the lower rim

Pointed carries the eyelid returns to the two actual lash ends, preserving
the lower arc's central depth. Bowed keeps the original corners and
changes only the lower half from a sine to its square, producing a
parabolic return in the eye frame. The far cheek shears the lower
globe toward the nose. Combining these changes directly (leaf) brings
the lower rim across the far pupil at the default pose. Spanning the
projected chord instead (chord) clears the centre but crosses the old
cheek return. Both stop before rendering.

Wrap carries the cheek around the new arc. Resolve transverse position
along the projected chord in the rolled head frame. Release the shear
on the far cheek's outer return with the same sine that carries the
rim toward the corners. The lid and socket each share 37 vertices with
the opening. Pointed and wrap join all four corners within 1e-7 at
29°, 32° and 35° yaw crossed with −2°, 1° and 4° roll. The pupil and
glint stay visible. No visible iris leaks beyond the opening in the
strict nine-pose checks for pointed, bowed, wrap or fore.

| Plate | Eye white area, far / near | Near white at y275.5, nasal / temporal | Opening through pupil, far / near | F1 / colour distance |
|---|---:|---:|---:|---:|
|1112 arch|328 / 865|17.03 / 3.96|27.42 / 45.03|.329 / 38.3|
|1118 pointed|277 / 665|11.90 / 3.93|25.61 / 45.00|.328 / 38.3|
|1119 bowed|264 / 698|16.93 / 0|23.83 / 45.00|.328 / 38.3|
|1120 wrap|197 / 411|6.19 / 2.14|32.51 / 42.47|.329 / 38.3|
|1121 limbus|same as arch|same|same|.328 / 38.4|
|1122 wrapink|same as wrap|same|same|.330 / 38.3|
|1127 fore|same as wrap|same|same|.330 / 38.4|

Visible SVG fills before ink, rounded in square or linear drawing units.
The near white survives on each side at the pupil in wrap, but the
nasal run shrinks to 1.04 by y285.5. At y275 the teacher has pale runs
at 704–711 and 755–770 even at a minimum channel threshold of 220.
Pale skin can run into white. Do not equate threshold length with exposed
sclera. Bowed loses the outer interval. The smaller total far white in
wrap coexists with a taller opening under the pupil.

## Isolate the iris line

At y298 in the teacher a dark segment from x635–643 survives three
thresholds, with another near x739–740. These are absent in arch.
This suggests an iris border or lower lash. Test only the former.
Limbus and wrapink add a closed stroke around the upper pigment in arch
and wrap respectively. Line depth hides it behind other materials. Clip
the pen footprint to that same visible fill. Every other exported path
is identical within each pair. Native differences fit [626,757) × [255,300).
At green excess 15 the largest pupil islands have 36 and 70 pixels in
all six initial plates, despite a report that the green vanished.

## Why an eye change moved a hairline

Wrap shortened the temple outline. Its second visible run began at
(624.39,274.66) instead of (623.15,263.96). The fan at depth .362 was
above the white (.360) and behind the iris (.365), lid (.377) and lash
(.380). The new lower return alone hides six sampled rail points at
32°/−2° and hits the rail in four of nine poses. The earlier
[globe check](../2026-12-25-globe/README.md) measured little area loss,
which did not rule out an interrupted line.

Fore moves the fan and attached sweep as a unit to the first forelock
depth .3848. No sampled outer rail point is behind an eye layer in the
nine poses. The wind branches remain joined, with no new winding change.
The fan gains 22.77 square units. The native difference is confined to
[615,659) × [240,289). Only the far fan, its outline, lash, socket and
lower lid change in exported paths. No pupil or glint path changes.

## Independent reads

Each new report went to a fresh reader. The six reports flagged face,
hair, arm and clothing simplification. The same three 128-square crops
in all plates show cream fold and train at (0,736), hair over the near
arm at (896,672), and train under rose light at (288,896). They contain
neither eyes nor the claimed bow.

* At 3×, 1119/1112/1120/1118 and reverse: bowed tied with arch or
  pointed. Both still see round eyes and blunt lashes.
* At 3×, 1121/1120/1112/1122 and reverse: both prefer wrapink among
  these four. One described more compact pink despite comparable
  near rose area (637 in wrapink's underlying wrap versus 634 in arch).
* Native heads 1120/1118/1122/1112/1119/1121 and reverse: weak limbus
  preference and no clear winner (limbus or bowed if forced).
* Whole 1112/1122/1118/1120 and reverse: weak wrap and weak arch.
* Close 1122/1127 and reverse: two ties. One described identical pixels.
  The altered hairline is small but verified.

Keep fore for the consistent depth order and two open flanks. Keep arch
as the native comparison. No whole pass. Pause eye changes.

## Return to composition

The last whole rubric scored composition 3. The existing mint wash
varies only vertically. Test that premise before interpreting colour
component endpoints as geometry. At y630, median RGB in 9×9 patches
at x100, 275 and 540 is (170,214,179), (150,209,183), (124,202,187)
in the teacher. Maximum within-patch channel ranges are 0, 3 and 1.
All three draft medians are (142,209,187). The teacher's red component
also falls left to right at y470, 510, 590 and 670. The last right-hand
patch has range 17 and may graze a different surface. A changing light
direction is a candidate. These samples do not locate a new boundary.

## Replay

Run `bash docs/evidence/2026-12-25-rim/replay.sh` from the project root.
The study patches are incremental. To repeat the rejected constructions
apply `apply.sh` with a private copy of the recovered arch tree and
`leaf` or `chord` as its second argument. Use that copy's package and
root on PYTHONPATH. The previous lid study's section.py fails for leaf
and pose.py fails for chord. Neither is in the review set.

Each visible study uses 22,695 faces. Two checks per new build gave
byte-identical native frames. All comparison panes were checked against
their inputs. During cleanup the running fore shell read the changed
tail of its script and exited after writing the SVG and build report.
The checks and tests resumed from those outputs. All six figure sources
and renderer modules were byte-checked against the factored patch replay.

All six passed 11 tests each, 154–225 seconds per run. Six independent
report reads, six enlarged comparisons, two native head comparisons and
two whole comparisons. The recorded baseline remains unchanged.
