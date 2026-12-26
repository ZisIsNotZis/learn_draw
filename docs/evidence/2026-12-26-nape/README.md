# The ear follows the nape · 26 December 2026

58 is [rake](../2026-12-26-rake/README.md) 94. Its downward nod was
coupled to moving the ear down and away from the bearing shoulder.
26 lets the ear follow the raised nape while pitch lowers the chin.
Carry the brim, fringe and skull together. Do not move eyes, nose or
mouth individually. At the working pose this brings the skull 13.685
units right and 5.95 up. Neither the projected arm chains nor the
supports under the blouse and lap move.

79 keeps that seat and takes the [canthus](../2026-12-26-canthus/README.md)
curl, brow locks and longer lip and nose accents. Narrow the far temple
fan. Weight the outer lash, add paired tapered strokes above and three
diminishing accents below. This is a grouped test of framing and ink.
The first longer strokes on the heavier ridge left the face on some
turns. Bringing both roots in along the lid and shortening the outer
stroke keeps all four upper tips on skin over 27 views.

## What moved together?

| position | 58 | 26 | 79 | teacher study |
| --- | --- | --- | --- | --- |
| nose mark | 646,325 | 660,319 | 660,319 | 660,318 |
| lip | 665,359 | 678,353 | 678,353 | 682,353 |
| chin | 678,384 | 692,378 | 692,378 | about 690,379 |
| far pupil | 626,284 | 640,278 | 640,278 | 629,277 |
| near pupil | 716,285 | 729,280 | 729,280 | 725,275 |

The common motion explains most of the lower-face displacement but
moves the far pupil farther from its counterpart horizontally. The
teacher's largest connected green regions give 95.84–96.01 units
between centres and a rise to the right of about 1.2° across four
green-excess thresholds. The authored centres span 89.3 and fall
1° to the right. Chromatic centroids and geometric centres are
different witnesses. Neither measures an object's perceived gaze.

The model gives both pupils one shared displacement, so their
separation before visibility is set by the two orbits. Under the
current orthographic projection it is twice the orbital half-span
times the cosine of yaw. Pitch and lowering the gaze cannot reverse
this slope. Roll can. Varying yaw also moves nose, jaw and fringe.
Keep that coupling explicit when comparing yaw to orbital spacing.

## Rebuild and check

Run `bash docs/evidence/2026-12-26-nape/replay.sh /tmp/nape` with a
new path from worktree root. Use poise/compare.py on the artwork.svg
files in order 58,26,79. Pipe checklists.txt through scripts/portrait_scores.py.
Only axis.py and external comparisons need the teacher. Use the
[rest](../2026-12-24-rest/README.md) feature sample for nose and lip.

| plate | 11 tests | edge F1 | colour distance | native SHA256 prefix |
| --- | ---: | ---: | ---: | --- |
| 58 reused | — | .342 | 33.6 | a1b5cc3085e3 |
| 26 | 243.004 s | .315 | 33.8 | 5500aba932da |
| 79 | 244.791 s | .314 | 34.0 | 2c9c0ae203ef |

Both builds repeated SVG and normalized report with no teacher, then
checked manifest, detail panes and duplicate native renders. The edge
alarm fell on both. The 14 compared hand, digit and skirt paths and
train sections remain unchanged. Visible far arm x587–615, y602–706.
Palm x794–854, y834–876. Blouse falls x632–712, y624–700.
The shared detail at (896,512) covers sleeve and hair, (576,576)
covers bow, far sleeve and arm. The other pane is the long hair near
the arm at (960,640) on 26 and brow/fringe at (704,192) on 79.

The crest and far fringe follow the head. The bank running to the
shoulder must deform. The jaw and neck share vertices over 27 views,
with a simple triangulable neck and rear hair rooted on the brim.
The three tested balance settings preserve both arms, blouse, palm
and apron grids relative to 58 at the same setting.

## Blind readings

A saw 26/58/79, B saw 79/58/26. Both single readers described a
downward gaze before comparison. 26 read as holding a handle and 79
as inspecting a glowing object. Both later found the upright seat,
hair and ribbon at the cuff unconvincing. The first crop is the
image-right sleeve, despite a description of it as far collar.

A chose 58 for expression and found 26 and 79 more level. B tied
58 with 26 and called 79 more alert. Neither preferred a new plate.
Both found the right fingers around (850,885). Their other endpoint
at (665–680,685–690) lies on shirt fabric, outside the far arm.
Keep the B and C responses but do not credit this as evidence of an
accurate two-arm read. A withdrew a floating-shard objection after
recognising the same feature in the teacher, counted an intentional
contour and restricted the expression bonus to 58. B upheld F after
rechecking scale and placement. Both identified mint, blue/navy,
cream, cyan and coral. Their F scores 3 and 5 require adjudication.

The visible bow ribbon spans x423–781, y452–670, apron x498–816,
y707–923, waist wing x536–594, y648–762 and two tuck shadows
x642–693 and x728–740 in all three files. The crown shifts from
x670–908, y59–242 to x684–922, y53–236. Presence of layered paths
alone does not establish their readability.

## Structural counterexample

At −2° roll, orbits.py compares two ways to separate the eyes, with
no rendering or fitting. On 26 and 79, increasing the transverse
half-span from .69 to .74 head radii at 35° yaw puts three and four
far-lash vertices respectively off the face. Turning to 29° instead
takes the orbital chord from 89.30 to 95.35 with no tested eye or
lid vertices outside. But the nose now projects at (669,322) versus
(663,322) with the turn alone held at 35°. This vertex test does not
prove containment of edges or the quality of a pose. Prefer testing
a smaller turn about an anchored neck, keeping the lower head of
58 as control, over widening the orbits through the cheek.

## Decision

All three verified readers located the seated figure and lower shard,
sampled RGB 127/204/191 and found x717 at both tolerances. The third
reader saw 58/79/26, recognised the palette and scale but missed smaller
field tails and skirt detail and objected to smooth sky shading. Keep
that judgement with a caveat. The teacher sky itself varies from
(196,217,219) at (300,20) to (209,219,223) at (300,300). This alone
does not justify flattening it. F median 3. All three plates score
**4 / 4.5 / 4.5 / 2.5 / 5 / 3**. No promotion. Retain 58 for expression
and treat 26 as a construction study only.
