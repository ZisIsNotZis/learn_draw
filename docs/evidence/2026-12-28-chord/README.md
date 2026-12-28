# Chord · R1c 142 · 28 December

From [Pitch](../2026-12-28-pitch/README.md), commit 7cf68607.
Run `bash docs/evidence/2026-12-28-chord/replay.sh .tmp/chord-replay`
from the active worktree with an unused path. For the earlier comparison
run test.sh from this directory via bash at worktree root with two
arguments, the rebuilt Pitch plate directory and a fresh output path.

## Does keeping the eyes apart convey three-quarter view?

Preserve head scale. Let the band take 1/8 of additional yaw beyond
32°, leaving the cranium at 49° and the eyes at 34.125°. A transition
from 29° at 1/5 left lashes outside the cheek in three poses. The new
band passed the 30 poses in Pitch validate.py. Compare 52 (band),
84 (band plus a nose and mouth turning between skull and band), 67
(Pitch) and 36 (teacher). Both new studies passed nine plane cases.
Partial checks both .364 / 50.4, incomparable with full frames.

After check, native upper windows x405:1024 y0:505. Two independent
reads in orders 52/67/84/36 and 84/67/52/36. Both found the studies
more frontal than 36. A saw a quiet forward look slightly left,
similar eye widths, clearer nose and pursed mouth in 84. B saw a
leftward gaze, narrower far eye and mildly wistful 84 against more
neutral alternatives. No shared winner. At y270 the eye spans in 84
are 622–654 and 703–765, so equal apparent width cannot be explained
by equal horizontal extent. Pupil boxes in 52 and 84 start at
(629,276) and (718,273), sizes 5×8 and 8×9, against (627,274)
and (722,271), 6×7 and 7×9. Restoring spacing alone failed.

## Whole design

Carry 84 for legibility. At x625 and 650 dark far lash starts at
251 and 259 versus 245 and 258. Lift the temple end with its pigment,
open the near lid down. Lift alone broke far lash containment at
roll −7° in seven cases. Turn the raised corner inward along the cheek.
All 30 poses now pass. Extend the upper hair return on a tangent,
broaden the lower loop, lengthen the two eddies and carry the bank
ink round the bend. Bring the two colours of each foreground light
closer in hue while keeping hard planes, screen light and skirt ink.
Combined review cannot isolate contributions.

## Full gate · rejected

8m17s isolated replay, 11 tests, repeated build and check, pose,
wind, panel and reflection checks passed. Ten skirt strokes enter
reflections. PNG SHA256 f93ed6a82b74bcd1a9ce07b9b5e89c054463f2cb0a3f2a3a7ef4753b41cfcff2.
Edge F1 .455, colour distance 29.9, coverage .816. Report regions
(960,640), (896,512), (256,768) are 64px squares around the right
hair/sleeve and left skirt, not evidence about facial expression.

Run scripts/portrait_scores.py with checklists.txt on stdin.
All three calibrated (127,204,191), x717 twice. Native read then
pair and regions. A and B recognised the seated girl, palette and
layered eyes. Both saw alert open eyes, weak marks, floating graphic
pieces, broken contour and a disjoint lap. A saw an oversized head,
dark cuff blocks and one hand but looked for another below the bow.
B saw both hands, an upright torso and an extra frame crossing
(no location supplied, unconfirmed). Both rejected panel crossing.
A reported a right hand crossing, B was uncertain. Mesh and emitted
paths agree: far/near panels overlap belt by 113/354 samples and
miss lower seam, palm and thumb overlap teal skirt by 110/422,
four fingers extend beyond. No evidence of a hand below the bow.

F split 1 vs 3. C confirmed scale, rejected placement, smooth mint
sweep and reduced chair/skirt crossings. Median F 2. Treat C's
estimated +32px face offset cautiously. Look light.py shows pupil
boxes start 2px right and 4px left of teacher, nose mark 9px left.
No basis to translate the entire head. Versus Pitch, differences
above 5 RGB levels in x405:1024 y0:505 lie inside x580–797 y169–400.
The upper frame did not move. Near eye white components on nasal
and temporal sides changed balance (372/381 vs teacher 270/526).
This is a colour diagnostic, not an aperture area measurement.
At x25 upper pink appears at y216–232 and 266–288, split where
teacher is continuous 205–275. Lower return 332–373 vs 316–373.

Keep Return. Stop adjusting rotation and eyelid endpoints in isolation.
Study how the temple, cheek and surrounding hair shape the visible
face and relative eye whites before any further full build. For the
lap, trace the major negative spaces between wave, chair, streamers
and train as a construction lesson. Altering light hue alone left
the facets competing with the sitter.
