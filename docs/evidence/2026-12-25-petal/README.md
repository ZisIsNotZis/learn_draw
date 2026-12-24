# How much of the facing should turn back?

From the repository root run `bash docs/evidence/2026-12-25-petal/review.sh`.
The four isolated builds start with [the pleat controls](../2026-12-25-pleat/README.md).
The teacher enters only at comparison. Draft IDs identify the first native check
in each build. Both new manifests report 23,406 faces, no missing objects or
undeclared parts. The 11 tests passed in 189.758 and 192.397 seconds respectively.
Each new pair of checks produced identical PNG bytes.

|draft|construction|cool reverse / mint front in knee window|whole visible train|edge F1 / colour distance|
|---|---|---:|---:|---:|
|992 lappleat|old narrow turn|368 / 764|124111|.318 / 39.6|
|995 openloop|full span|632 / 7095|114122|.323 / 39.4|
|999 shortloop|gather toward shin|624 / 5100|117604|.320 / 39.4|
|1000 petalloop|also roll back free leaf|2828 / 2896|117624|.323 / 39.4|

PNG SHA-256 in new draft order (coverage .736 and .738)

    4c9bf7f661eff00e82c53f166d2da36aaccf0609c8abc39f0ea5034430012470
    65501ec73de65a17e058533a45946154884deea6e5e23b8c06dd1a63224e20e0

## Separate reach from turn

If the broad flap hides the base of the seated figure, narrowing the gather
should restore some dark cloth even when the free leaf curls inward. Raise
the fullness envelope between knee and hanging loop from sine squared to
sine to the sixth power, preserving both anchors and peak. In the second
trial reduce slack with rise on the way back to the seam, easing out toward
the loop. Across 15 knee placements only the underskirt changes from openloop.
Depth and endpoints hold. Both trials share the first nine rows through the
outer turn. At column 26 the default projected fold to free edge distance
increases from 5.95 to 50.19 with the roll.

The dark three-layer fold still hides its valley. The crossing probes found
no intersections. Between knee and loop the front keeps its winding but
some reverse triangles face like the front. Counts across poses are 0,
8–53, 14–46 and 0 respectively (default 0, 30, 29, 0). A projected turn
alone does not establish a collision. Petalloop is the stable reverse control.

Clipped SVG areas above use x480–641 y875–946 for the facing. Both recover
about 35% of the dark area lost on opening. Their returns look different
even with nearly equal train areas. At y905 the teacher's cool run spans
506–557, versus 483–489 and 483–567. Both lose it by y925 while the teacher
continues toward y945. Neither solves the taper.

## Independent reads

* Native reports r999a and r1000a raised slab hair, expression, rigid torso,
  skirt volume and a dark stroke through pink. Check the location before
  changing the bow. The first window covers hair, cuff and arm, the second
  pale fold and train. In the third (288,896; 128 square), crop.py finds
  vertices only for A-skirt-valley-knee-1 from (408,913) to (288,1006)
  in both drafts. This is a skirt line under rose light.
* Single-image action reads r999b/c allowed sitting or suspension and sitting
  or crouching from the skirt spread. r1000b could not separate standing,
  sitting and floating. r1000c saw standing or hanging. No clear support.
* At 2× (200,748; 440×276) r1001a ranked 1000 above 999 above 995 for
  the blue return. Reverse order r1001b preferred 999's narrow turn.
  Whole frames r1002a ranked 1000 above 999 above 992. Reverse order
  r1002b tied the new pair above 992. Both remain upright.
* Take 999 into the whole gate for the two unprompted seated possibilities.
  The small sample cannot establish a general preference.

## Whole gate · 999

All three independently reported RGB 127/204/191, right edge 717 at both
tolerances, seated subject on right under the hat and jagged warm pink
across the lower left/centre lap. Native draft first, teacher and layout
pair second. Raw scores follow.

|reader|A|B|C|D|E|F|largest problem|
|---|---:|---:|---:|---:|---:|---:|---|
|r1003a|3|4|3|4|5|2|expanded lap and lost chair/skirt layering|
|r1003b|4|5|5|4|4|4|large simplified lap and displaced pink zigzag|
|r1004|4|4|3|3|4|3|compact lap, upright pose, weak panel overlap|

Keep paired means A 3.5 B 4.5 D 4 E 4.5. Third read settles F at 3.
For C both 3s enumerate five passing connections/edge checks and reject
the unified outline. That checklist maps to 4 under the rubric. Record
C 4 by checklist with raw disagreement retained. Even taking C 5 would
leave A and F short. All three see a less downcast gaze. The second and
third doubt the chest/hand crossing. No promotion or person review.

## Why opposite size advice can coexist

bands.py splits each 80-high strip into equal frame quarters. Percent of
each cell below PIL L 100, teacher then draft, left to right:

    y624   0  0  8 10     0  0  4  7
     704   3  3  6  5     1  2  1  2
     784  31 32  9  9    25 23  4  8
     864  52 48 33 30    67 36 32 29
     944  30 30 62 19    34 36 70 16

At 864 the left half totals nearly agree while adjacent quarters diverge
in opposite directions. At 784 both left quarters are lighter, at 944
both are darker. Those signs persist at L 130. This measures all darks,
including overlays and hair. It cannot identify a physical skirt edge.
Freeze the facing. Separate the high lap boundary and panel overlap from
the sweep on the floor by checking material ownership across these strips
before changing the seated supports. Avoid scaling the whole skirt.

## Two turns around the dark wedge

Run the last three lines of review.sh with r set to the saved run directory,
p and py as defined above in the script. owners.py samples at pixel centres,
using the same even-odd cloth and nonzero light spans as the screens study.
The columns below give percent of each 256 × 80 cell. Lit train is a subset
of train. Dark is the observed L < 100 across all materials.

|top|left|train|lit train|dark|other main surfaces|
|---:|---:|---:|---:|---:|---|
|784|0|29.67|6.02|25.25|cream 41, field 29|
|784|256|31.93|9.14|22.90|underskirt 58, cream 9|
|864|0|67.25|0.62|67.42|cream 31|
|864|256|93.94|58.06|36.39|underskirt 6|
|944|0|33.54|0|33.98|cream 34, far reverse 33|
|944|256|100|63.73|36.16|none|

No sampled train centre within a light is dark. At most 0.46 percentage
points per cell of train outside the lights are light-valued and at most
1.66 points are dark off the train. These small residuals include ink and
edge sampling. The two middle cells diagnose different causes. On the left
the pale return leaves a large wedge exposed. In the next cell the dark
cloth already fills almost all of the projection beneath the lights.

To distinguish the two edges, take the first dark run at least 12 pixels
long on each station in the left half. Six pixels beyond each end, the
teacher shows mint or cool blue on the left and salmon on the right.
The draft shows mint and pink. At L < 130 each recorded end changes by
at most one pixel. Endpoints below are inclusive.

|y|teacher|999|
|---:|---:|---:|
|810|170–232|absent|
|830|132–234|143–228|
|850|106–223|98–226|
|870|89–213|68–245|
|890|56–206|48–265|
|910|102–230|85–281|
|930|129–270|114–287|
|950|151–290|134–294|
|970|172–298|154–321|
|990|193–307|175–367|
|1010|209–316|198–390|

Both teacher banks reach their leftmost sampled position near y890. In
999 the pale edge turns there but the rose has already turned. At y890
the dark opening gains 8 pixels at the pale side and 59 at the pink side.
This is evidence against starting with a wider skirt. It does not explain
the missing high opening or prove a change of light will improve the pose.

### Generator probes without the teacher

phase.py evaluates five geometries in memory without rendering. All keep
the other four lights identical. The current rounded rose bank reaches
its leftmost vertex below the entry at y843. Reversing alternate flares
on the outside alone moves that vertex to y791, reversing longitudinal
drift to y852 and reversing both to y783. Putting the second cubic handle
directly below the first moves it to y825. No proper segment crossings.
The sampled centre of a rounded facet need not be its extreme. These
probes test the direction of a construction change, without judging art.

Next give the outer bank a distinct corner between the falling and
outgoing rays. Compare against 999 with cloth, inner bank and other
lights held fixed. Keep the camera light independent of knee motion.
Check whether the opening reads as a layered lap in the whole frame
and whether the dark fold still appears to cut the rose. No new drawing,
score, or baseline in this diagnostic.
