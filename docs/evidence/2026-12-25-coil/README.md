# The turn below the cheek · 25 December 2026

Can a strand leave room for the cheek and return to the neck without folding
through itself? Start with [browstack](../2026-12-25-sweep/README.md).
Keep the temple attachment, change the swing, then the section construction,
then only the depth. Retain softcoil for the next opening study and longcoil
as its shape control. Shortloop remains the whole-figure control.

| study | change | visible lock area | lowest y | edge F1 / colour distance | native SHA-256 prefix |
|---|---|---:|---:|---|---|
|1021 browstack|previous swing|2842.67|392.4|.320 / 39.4|4fda31481a83|
|1024 longcoil|broader turn, horizontal sections|2842.67|392.4|.321 / 39.5|c7623fc7a917|
|1025 softcoil|normal sections, constrained return|2742.85|393.3|.321 / 39.5|5badb2eace1c|
|1026 tuckcoil|same strand behind the front fan|1980.99|393.3|.321 / 39.5|6e808b6378fe|

Coverage .735 throughout. These are breakage alarms. Areas and heights are
in native drawing units before ink. Moving from 4½ to 3½ half turns and
damping the swing toward the neck shifts the left extent from 709 to 726.5
at essentially fixed area. At yaw 32 and roll −2 the old centre rays ended
on neck, field, neck (11, 4, 4 samples). All new paths end on 17 consecutive
neck samples. None directly reaches the collar there.

## Why the inner edge holds

Localcoil blends from horizontal to normal and limits half-width to 62% of
the local three-point radius with a tip taper. Interval 42 still reverses at
all three yaws (29, 32, 35) for rolls −2 and 1, clear at 4. Keep this as an
unrendered counterexample. Neighbouring sections can meet inside the ribbon.
Softcoil limits each side of the pair to 80% of its distance to the line
intersection and spreads the narrowing both ways at a quarter unit per unit
of arc. At station 43 the half-width is 2.48 against 8.45 in longcoil.

At all nine poses the three new rendered constructions maintain winding,
triangulate around the rim and pass the coplanar overlap and transverse
crossing checks. Both banks of all four rendered studies have zero hidden
stroke centre leaks at the sampled poses. Tuckcoil changes depth from .409
to .3944, leaving .0048 to the fan against .004 pen tolerance. At nominal
pose the fan hides centre stations 0–5 and both root corners. It takes
761.86 units² from the strand without exposing more skin. A thin separate
74.26 units² loop remains beside the 1906.73 main loop. Set this trial aside.

## Independent readings

Three report-only reads (1024–26) still found angular eyes and face,
blocky hair, rigid torso and arm and a simplified seated skirt. Check
locations against the bundle. The unchanged 128-square windows at (896,544),
(0,736) and (288,896) cover hair/cuff/arm, pale fold/train and train under
lights respectively.

At 2× with teacher left, 1027a saw 1021/24/25/26 and preferred 24 for the
return near the neck. In reverse order 1027b tied 25 and 24 ahead of 21 for
S flow, leaving 26 unplaced. Both still saw an angular isolated lock and
missing strand separations. Perceived tip height changes exceed the measured
spread of less than one unit. Whole frames in the same two orders produced
a near tie with a small advantage for the new group (1028a) and 26≈25
slightly ahead of 24 then 21 (1028b). Stiff posture persists. No gate passed.

## What shows through?

Window.py checks eight-connected components across the full frame with red
above 160, 180 and 200, area over ten pixels and bounding origin in
[730,770] × [286,335). At each cutoff the teacher has two islands,
browstack zero and all three new studies one. At 180 the teacher has cream
(749,308,19,21, 150 pixels, median RGB 240/230/219.5) and pink
(758,312,16,33, 296 pixels, 213/175/194). Longcoil has cream at
(755,312,12,17, 103 pixels), softcoil and tuckcoil at (750,316,16,14,
101 pixels), all 242/227/211.

In 25 and 26 the face owns (753,321) before ink. Rear hair owns (769,332),
(768,337) and (766,341), where the teacher shows pink. In 24 the curl
owns the last sample. Connectivity cannot identify the pink material.
Revisit the [ear trial](../2026-12-24-ringlet/README.md) under the new
opening against shaded inner hair. Compare neutral ownership across turns
before judging hue. The old ear comparison tied twice under a different curl.

Run `bash docs/evidence/2026-12-25-coil/review.sh` from the repository root.
Builds omit the teacher. Each new render has 23,478 faces, no missing objects
or undeclared parts, 11 passing tests and byte-identical native PNGs over
two checks. The comparison region is (580,160,320,300) at 2×. The recorded
run reused the control and split builds across workers. One check started
before tuckcoil finished building and was rerun after the SVG was available.
