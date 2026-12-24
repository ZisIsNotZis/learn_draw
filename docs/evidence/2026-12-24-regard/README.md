# Which way is she looking? · 24–25 December

The [saddleroll review](../2026-12-24-saddle/README.md) found the hands
and cloth legible together. Neither reader saw the teacher's expression.
Separate a change in jaw projection from a downward pupil shift. Compare
the raised orbit with and without that same shift. Do not infer the
direction of attention from a green patch's position in the frame.

## What survives when the eyes are covered?

In the teacher the warm face narrows to x690–691 by row 377. The prior
draft has x698–702 there. The second warm run on the right continues
into the neck. The small nose and mouth marks at a luminance cut of
210 already fall near the original x659–661 and x678–685 respectively.
The two green centres are within about three units per axis. The near
one is slightly higher than the far one, as in the draft. The separation
of the pupils is about 96 in the original and 92 in the study.

The old jaw's forward angle from vertical, atan(.21/1.32), is about
9°. The 9° nod cancels almost all that projection before the head turns.
Keep ear-to-chin length, pitch, yaw and roll. Swing the chin forward
to 20° in the head frame. This tests lower-face shape, not a deeper nod.

|Landmark|saddleroll|jawturn|
|---|---|---|
|Far orbit|638.5,280.8|same|
|Near orbit|730.9,277.5|same|
|Bridge|665.9,285.5|same|
|Nose base, not visible tip|666.1,329.9|same|
|Mouth centre|682.3,353.7|677.3,353.0|
|Chin|700.6,380.5|689.9,379.0|

The mouth follows the projected nose-to-chin chord and now sits slightly
too far left. The neck and five hair surfaces follow the jaw. The hat
geometry does not move. The visible brim changes because the hair moves.
Exported eye, lash, iris, glint and pupil fills are unchanged. The draft
chin now ends around x689–691 on row 376. At 27 combinations of yaw,
pitch and roll the face and neck share seven vertices with no proper
outline crossings. This does not exclude tangency.

Two fresh readers in opposite orders saw paired native head crops, with
identical removable CSS strips over both eye areas. Both slightly favoured
jawturn. One estimated the two tips at x244 and 248 in the crops. The
warm samples above give about 230 and 240 after subtracting the crop
origin. Two more readers saw the same pairs uncovered. One chose jawturn,
one tied them. A claim that the chin sits left of the eye midpoint is
unsupported. It remains to its right. Keep jawturn as a study. The
strip also hides the lowest fringe and part of the brow, so this cannot
isolate the chin from its neighbours.

## Why looking down is not a vertical translation

The teacher's upper dark band at x634 and 731 starts near y248 and 246.
In jawturn it starts near y260 and 255. These sections may include hair.
Raising the orbital band can let the same projected pupil sit lower
inside its opening. Test the constructions before rendering.

* orbitlift raises the sockets along the local vertical. Three vertices
  of the far lash escape the face at yaw 29°, roll −2°.
* sightline moves both pupils straight down in the rolled frame. Twelve
  far pupil samples leave the iris at yaw 35°, roll −2°. downlook
  combines both failures.
* browseat lifts the orbits on a sagittal arc about the ear line. One
  far lash vertex still escapes. lowregard adds a pupil displacement
  following the narrower eye's inward slope. The lash failure remains.

Move the broad point of the cheek with its orbital band. Let the far
eye's curved mapping determine the pupil translation of both eyes.
Leave the highlights fixed within the sockets. This is a stylised
displacement, not a model of rotating eyeballs.

|Orbital support|Original pupil|Lower pupil|
|---|---|---|
|Original|jawturn (p948)|lowpupil (p951)|
|Raised|templerise (p952)|templegaze (p953)|

At the default turn, the sockets rise 8.23 units. The pupil operation
adds (1.80,6.18) in image coordinates in either row. Only the two pupil
parts change under this operation across nine poses. The extra four
iris fills that change in SVG are newly exposed or hidden areas.
The raised sockets also change the cheeks, neck and dependent hair.
The two operations commute on the sampled geometry. The raised band
retains the lash and face support at all nine turns. The combined
variant passes the same 27 lower-face checks as jawturn. Tests of
the sleeve and hair from 26° to 36° kept a continuous arm edge.

## Whole and local reads

Two independent whole readers of jawturn and one per other trial
still saw stiff clothing, broad hair, simplified eyes and weak skirt
layers. The latter three whole reads are provisional. All four check
bundles locate region 1 at (960,576), over hair, cuff and arm. Region
2 at (0,768) is the train and cream fold despite shoulder reports.
Region 3 at (512,832) covers apron, lining and train. No automatic
region covers an eye. The claim that a pupil change moved the torso
is not supported by the paired SVGs.

At native size one reader put lowpupil first and templerise second,
tying the others. The reverse order preferred the original pupil
within either socket. At triple size both grouped jawturn and
templegaze at the top, with one weak preference for templegaze.
One could not see the green point in lowpupil. Another reported
weak highlights in lowpupil and templerise. Both have intact green
and white components. At the near eye, lowpupil has 70 green samples
and 23 white, templerise has 70 and 26. The white component's size
and centre are unchanged within each row. This does not measure
whether the gleam is legible.

Follow the largest eight-connected green and rose patches in the
near eye, using colour.py with channel margins 10, 15 and 20.
At 15, with y increasing downwards:

|Image|Green centre y|Rose centre y|Green above rose|
|---|---:|---:|---:|
|Teacher|275.2|283.9|8.7|
|jawturn|276.5|284.6|8.1|
|lowpupil|282.7|284.4|1.8|
|templerise|268.3|276.3|8.1|
|templegaze|274.6|276.2|1.5|

At the other margins the separation stays above eight in the teacher
and below two for both lowered pupils. These are colour centroids,
not globe centres. A displaced pupil also reveals different areas of
pink. In templegaze the green point returns close to its original
screen location while the rose patch travels up. Do not retain the
pupil shift alone. Keep templerise as a structural control. Next
distinguish the moving iris from the aperture through which it is
seen. The upper lid should be able to hide an arc without requiring
a smaller iris. A corneal reflection is a separate cue.

## Replay

From the repository root run `bash docs/evidence/2026-12-24-regard/review.sh`.
Use the project Python environment, Node and local Chromium. The script
prints its temporary root. All ten figure sources matched fresh replays.
Five structural counterexamples stop before rendering. Each new image
passed 11 tests and duplicate PNG checks. No change to the recorded best.
Edge F1 and colour distance are breakage alarms only.

|Study|PNG SHA-256 prefix|F1|Distance|Test seconds|
|---|---|---:|---:|---:|
|saddleroll|d38cd098d0eb|.320|39.8|reused|
|jawturn|70693f7255de|.316|39.8|173.9|
|lowpupil|c64784e03aad|.316|39.8|193.8|
|templerise|e9efd0c63ec9|.315|39.7|202.7|
|templegaze|0f73e098f6a8|.315|39.7|200.3|
