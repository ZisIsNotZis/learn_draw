# Releasing the far knee · 25 December

[The ray test](../2026-12-25-ray/README.md) identified a covered opening
above the dark train. Return to 999 shortloop. As the pale facing leaves
the ridge, square the remaining fraction of its excess width above the
throat. This doubles the initial rate of narrowing and lets the cloth
approach the turn more gently. The risk is exposing too much of the
dark skirt on the approach to the turn.

## What moved

At 15 near-knee offsets the only changed grid is A-fold-cream. Its rows
through the ridge and from the lower turn onward match exactly, as does
its outer rim. For both constructions probe.py checks the upper facing
triangles against all lower parts including the facing itself. No transverse
depth crossing at these poses. The near knee moves ±12 horizontally and
±8 vertically. This does not establish clearance for arbitrary motion.

Only the visible cream and teal fills, far edge and knee tension mark
change in the SVG. The PNG differences lie within (40,769)–(288,890),
exclusive end. No changed light or seated support. At y810 the trial's
cream ends at 152.6, the exposed train spans 152.6–284.5 and the rose
starts at 234.8. In the control cream ran to 284.5.

|dark interval, L below 100|teacher|999|1008 early|
|---|---|---|---|
|first sampled row with 12 consecutive dark pixels|795|820|805|
|y810|170–232|none|151–234|
|y820|149–236|184–231|129–231|
|y830|132–234|143–228|115–228|

The 5-unit stations start at y780. The upper opening returns but broadens
too far toward the left. The earlier appearance and the angle below it
are coupled by this one width law. Avoid further exponent trials.

## Independent reads

* r1008a/b saw a simplified, more upright figure, broad pale and dark
  panels, merged hair and simplified face. Pane 1 at (896,544) contains
  hair, cuff and arm. Pane 2 at (0,736) is cream and train, despite a
  collar attribution. Pane 3 at (288,896) is the train under light,
  not a bow. Each 128-square pair was verified against the source images.
* At 2× (0,704,512,320), teacher left, r1009a saw a tie (999 then 1008).
  In reverse order r1009b preferred 1008 for the sweep of the pale and
  navy boundaries. Both still saw simplified bends and overlaps.
* Whole frames in both orders, teacher last, tied for gesture and
  composition (r1010a/b). Both raised the upright torso and blocky locks.
  Keep 1008 as a local construction, 999 as the whole control. No
  promotion or new whole score.

## Why leave the hem

The same hair observation survives the light and facing controls.
shelf.py checks the brow above the near eye. At y175, 185 and 195
the entire x650–789 interval is a single bangs fill with L about 86.
In the teacher two runs around L104 flank a thin interruption. At
(713,175) the centre is dark RGB 11/61/87. By (722,195) it is pale
206/190/216 and at (726,205) pink 209/172/202. At x ±10 the blue
remains near 57/116/171. These samples suggest a parting which opens
onto another surface. They do not identify that surface. A different
overall dye cannot explain the break.

Next distinguish the shape of the swept locks from their shared shade.
Check what actually lies behind the fringe as the head turns, then
compare a higher separating cleft with a colour-only control. Preserve
the orbital anchors and test the adjacent banks for self-intersection.
[Prior brow work](../2026-12-24-brow/README.md) varied several
openings together with tip positions and tested skin shadow. Keep gaze and face colour fixed here.

## Reproduction

Run `bash docs/evidence/2026-12-25-release/review.sh`. With an existing
run directory as argument, reuse isolated builds and control checks.
The study reused 999. The new build had 23,406 faces and no missing or
undeclared parts. Native PNGs repeated exactly in both cases.

|draft|edge F1|colour distance|coverage|PNG SHA-256|
|---|---:|---:|---:|---|
|999|.320|39.4|.736|4c9bf7f661eff00e82c53f166d2da36aaccf0609c8abc39f0ea5034430012470|
|1008|.321|39.3|.739|d8b3add322594bc64971aac325f82b8500e777a474db38aaf7283ab4c99bb775|

All 11 tests passed in 160.696 seconds on 1008.
