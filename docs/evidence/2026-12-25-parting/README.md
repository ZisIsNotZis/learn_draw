# What the swept fringe reveals · 25 December

The [brow samples](../2026-12-25-release/README.md#why-leave-the-hem)
showed a dark interruption opening onto pink. A thin line might indicate
two locks meeting, exposed skin, or a lock behind the first. Test the
current depth model before deciding what to draw. Carry shortloop as
the whole control. Keep all tips, orbital anchors, face pigment and
expression fixed. The earlier [brow study](../2026-12-24-brow/README.md)
moved tips and multiple clefts together.

|Brow fan|Original second cleft|Higher second cleft|
|---|---|---|
|Shadow dye|999 shortloop|1011 highpart|
|Temple light dye|1012 litpart|1013 bothpart|

Move the intervening root from the tip end of the fall toward the
main part (fraction .78 to .14). The two banks share the same swept
coordinate map. Only samples 100–126 change across all nine yaw/roll
pairs. Both colour comparisons change exactly one SVG fill attribute.
No teacher in the isolated builds. No visibility cuts.

## A gap can expose the back of the head

At yaw 32°, roll −2°, integrating the signed visible SVG loops gives
707.63 square units released from the front fan. The face gains 525.96,
rear hair 88.12, the fine forelock 69.45, brow 24.01, brim underside
0.09 and lash 0.008. Net area discrepancy below 0.001. The tiny brim
fragment is detectable in the vector output even though no nominal
pixel-centre ray found it. Its perceptual effect is unknown.

|Frame y|Right edge of face before hair|New gap before clipping|What can show|
|---|---:|---:|---|
|185|684.4|703.5–706.7|rear hair|
|195|704.6|705.3–712.5|rear hair|
|205|723.6|708.1–719.4|forehead|

These stations are integer heights. At 195.5 the face already occupies
a sliver of the gap. The teacher's pink at (726,205) is still under the
front fan in the trial. Shifting the whole opening toward that sample
would put its upper end farther beyond the forehead.

At fixed yaw 32°, changing roll from −2° to +4° moves the right edge
of the forehead at y195 from 704.6 to 718.8, while the left edge of
the gap goes from 705.3 to 699.0. Of the newly exposed sample centres,
face/fine forelock counts change from 523/73 to 273/374. A one-surface
interpretation of the gap fails. The facial outline uses a projected
skull apex and a Bézier tangent tied to yaw. The front fan mixes hat
anchors, a projected orbital shelf and a shear in the picture plane.
The tests establish relative motion, not which projection is at fault.

## Checks and independent reads

The historical brow sweep rejects the existing control at yaw 32°,
roll +1° because an eye outline vertex lies behind the fringe. Recheck
the current layered lids. Both fringe outlines have no proper crossings.
Membership of every eye outline vertex in the fringe is unchanged at
yaw 29°, 32°, 35° crossed with roll −2°, +1°, +4°. Some lash vertices
become visible. The globe study's strict depth test finds zero exposed
iris outside the aperture in all 18 eyes and preserves pupil and glint
area. These are sampled poses, not a proof for continuous motion.

* One provisional native report per new frame (r1011–13) still found
  simplified locks, eyes, stiff clothing and a weak seated silhouette.
  The three 128-square windows at (896,544), (0,736), (288,896) contain
  hair/cuff/arm, cream fold/train, and train under light. No collar
  or bow in the last two. All three windows lie outside the changed area.
* Independent 2× comparisons (520,96,384,320), teacher left. r1014a
  tied all four in table order by rows. In reverse r1014b weakly favoured
  1012 for a flatter crown and broken rhythm. Its outline is identical
  to 999. Both saw a cap with angular cut-ins and insufficiently distinct
  swept locks. Neither found a clear expression improvement.
* Whole comparisons, teacher last. r1015a tied all four in order
  1012/999/1013/1011. In reverse r1015b put 1011 and 1013 together
  with 999 effectively level. No reliable preference.

Retain 999. Do not advance a score or promote a baseline. Stop deepening
this opening. Test a swept lock with a root on the turning forehead and
a free tip over a second lock, using depth to expose its neighbour.
Compare with the existing single fan across turns. Check for exposed
brim and rear hair above the brow before judging the character.

## Reproduction

Run `bash docs/evidence/2026-12-25-parting/review.sh` from the worktree.
An existing run directory as argument reuses builds and control checks.
This run reused 999. The three new isolated builds each had 23,406
faces, no missing objects or undeclared parts. Both native PNGs matched
per frame. Comparison panes were checked against source crops.

|draft|edge F1|colour distance|coverage|PNG SHA-256 prefix|
|---|---:|---:|---:|---|
|999|.320|39.4|.736|4c9bf7f661ef|
|1011|.321|39.5|.735|925f074d076e|
|1012|.319|38.9|.738|346d260a3ff8|
|1013|.321|39.0|.737|18973bcaa59d|

All 11 tests passed for each new build in 182.046, 181.663 and
184.293 seconds respectively.
