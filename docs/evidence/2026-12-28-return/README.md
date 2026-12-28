# The lining around the thigh · 28 December

[Turn](../2026-12-28-turn/README.md) traced a light connection from
blouse to arm through the apron. [Masses](../2026-12-26-masses/README.md)
had already separated the arm by colour without a pose win. Can a
real opening of the facing explain the seated support when the dye
alone could not? Require the native reader to recover the seated
support, then check the whole plate and the same cream connections.
A new stripe or separated colours alone cannot pass.

## Making the fold

Use the repaired Response shoulder with the original hanging hand.
Gather up the apron from the short pleat toward the side. Bring
the sewn edge and both leaves of the facing up together while
leaving the bottom of the fold in place. The reverse now opens
under a higher arch. Keep the hanging loop and train grip.

Three failure modes mattered before ink.

* A fixed lift passed all nine seated hip offsets, but crossed the
  side boundary when the knee rose. Slack above the crest limits
  the lift. The side bows outward from the gather toward the seam.
* The original woven stripe stretched across the newly opened
  lining. Near the hip, carry its width in projected length along
  each returning warp, blended into the existing course. This is
  a drawing convention, not a physical cloth simulation.
* A painted gap could conceal an intersection. pose.py verifies
  the sewn row, paired projected knots, strict front-to-back order
  away from the fold and transverse clearance. poses.txt gives
  (response, hip dx, hip dy), crest x/y and side opening height.
  All 27 pass. The main plate crest is (769.67,746.29).
  Ink follows the side edge and one warp down the inside of the roll.

sections.py traces pre-ink depth at native sample centres. At row 775
x746–798 now exposes blue lining. In Turn the pale front returned
at 790–811. At 764 the stripe divides around x759–781 of lining.
At 752 there is still a pale tongue at 785–800. See sections.txt.

## Why restrict further local comparisons

Six earlier 28 December panels used the identical Fan bytes. Run
scripts/portrait_scores.py on each sibling checklists.txt. These are
paired observations, with different tasks and contexts across panels.

|Panel|Fan ID|features|composition|other IDs with identical six-axis result|
|---|---|---:|---:|---|
|Gust|68|2.5|3.5|43, 95|
|Response|56|3|3|37, 82|
|Current|19|3.5|3|72|
|Orbital|25|0|3|93|
|Balance|63|3|1.5|none|
|Turn|26|.5|.5|none|

Features and composition never cleared 4 in these controls.
Six of eight alternatives tied within panel, including both
historical Response plates later found to have shoulder crossings.
Between-panel changes alone cannot rank treatments. Keep the
rubric and require a qualitatively different whole read before
spending more formal comparisons on small surface changes.

## Reproduction

Run `bash docs/evidence/2026-12-28-return/replay.sh .tmp/new-return`
from root with an unused path. Use the resulting plate as PYTHONPATH
after its A-full-figure-v2 directory for sections.py. Run the Turn
bridge.py with image.jpg then native checks in the order below.

|ID|source|F1 / distance|native SHA-256|
|---|---|---|---|
|71|Fan reused|.433 / 27.4|f940d89faaf1c75c1e4b5902a8184549326cfd8f8c17f232006c26d6f101d8e4|
|32|Return|.434 / 27.4|723af4a255c7c59284b60772702e3a58547f94ed1077cf32852968263ee74326|

Two isolated SVGs and check rasters agreed for 32. 11 tests in
192.917 s. Response verification passed. At all five scales 32
separates like the teacher, while 71 joins. See bridge.txt.

## What readers recovered

The isolated native read was a slightly worried young witch sitting
sideways on a broom, uncertain legs and support behind angular light,
a cape merging into the background. No broom was authored. The same
misreading occurred in [Rake](../2026-12-26-rake/README.md). Even the
[teacher](../2026-12-27-support/README.md) has ambiguous support.

A saw 32 first and B saw 71 first. Both got seated figure on right,
pink shard (B on follow-up), 127/204/191 and x717 twice. Both saw
navy, blue, teal, cream and pink, round level eyes and a scratch for
the nose. A found the chest cluster a little clearer on 32 but no
panel crossing. B saw a panel crossing in both and a small bow shift.
Both missed the hand crossing. A corrected B3 to pass for visible
fingers on the hanging hand. B confirmed F3 and F4 pass despite the
stricter joint match flag. No two-point dispute. Run
`scripts/portrait_scores.py` with checklists.txt on stdin.

Both **4 / 3.5 / 3 / 1.5 / 3.5 / 1.5**. No promotion. Neither
identified the lining change unaided. Compiled fills on 32 place
near panel at (665,675) and (680,690), waistband at (680,720),
far arm ending at row 724, hanging palm on 832–888 with index on
879–894. The three check windows cover the lower right field, loose
hair and near eye. No new central hand.

Keep the load-limited turn for construction. Close the local
arm-separation hypothesis. Check how the teacher treats occluding
contours, inner folds, focal facial marks and foreground reflections
across the whole plate before committing another full render.

## Whole-picture evidence before the next design

Run ink.py on the same inputs as bridge.py. For each fixed window
ink.txt reports local luminance minima per thousand samples, recovering
on both banks along either axis at distance 2 then 5, with contrast
over 30 then 60 at each distance. This includes narrow dark objects,
compression and double edges. A broad solid or a dark line against dark
cloth can disappear from this test. JPEG and browser antialiasing differ.
Neither counts nor threshold responses are drawing targets.

At all four settings both drafts have fewer narrow dark accents around
eyes, shoulder, waist, lap, wrist and train, but **more** at lower face
and wind. For instance at 2/60 teacher versus 32 gives 18.7 vs 3.9
at the wrist, 25.2 vs 9.1 at eyes, 8.9 vs 10.8 below them. Uniform
darkening would reinforce areas already emphatic. In the actual SVG
both arm sides and both index banks use contact ink, the same category
as internal seams. Test ownership and contrast on visible outlines
against interior creases, distinguishing missing strokes from low
contrast over dark fills and loss through reflected light. The lower
face counterexample also calls for shape and placement, not heavier
ticks. No conclusion yet about artistic merit.
