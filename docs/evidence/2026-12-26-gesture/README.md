# Gesture across the whole figure · 26 December 2026

**1341, internal only.** Test a coordinated change to gaze, hand and
foreground against [liftrim](../2026-12-26-stream/README.md), reused
as 1342. The prediction was that looking down toward the skirt,
tightening the grip and repeating its angular turn in the light would
make the seated gesture clearer at native size. Require independent
whole preference as well as viable contact. No overall win.

## Construction and counterexamples

- The pupil falls within the iris and the shared excursion of both
  eyes increases. Both upper lids settle and the brow flattens with
  a small tilt. The forehead fan descends with the eye (smaller
  subtracted rise in screen coordinates). The outer tip stays fixed.
  This does not rotate the skull or raise the hat.
- The [grip](../2026-12-24-grip/README.md) is intentional. The skirt
  should cover fingers returning around its free edge. In a first
  geometry probe the heel lined up with the selvedge and the index
  went behind it, but the palm covered **zero** cloth. A tip depth
  check alone admitted a floating grip. Reject before rendering.
- Locate the wrist centre a third of a wrist half-width outside the
  local edge. Roll the knuckle rail 45° about its index bank and
  interpolate depth across each digit root. Grow a rounded thumb
  normal to the heel and keep ink on the outer banks and tips. Instead
  of hanging a crease from knuckle height, find where the index
  centreline returns past the selvedge. Start the tension line there
  and walk the triangulated cloth in material coordinates. This is
  projected tension, not a force solver.
- The nine hip offsets (±8 and zero along each axis) leave 88.27–96.96
  square units of fabric under the palm, versus 6.18–206.10 for
  [thenar](../2026-12-25-palm/README.md). The absolute covered area
  at rest falls from 376.56 in the earlier wide grip to 92.65. The
  index loses 98.49–104.35 to fabric. At rest 39/50/69/100 percent
  of the four digits remain. No transverse limb crossings, inverted
  digit cells, lost seams or broken outer ink in that sweep.
- Two advancing pleats give the warm reflection a broad head and
  opening turns over the lap. A cooler rose crosses the mint field.
  Preserve the [two exits](../2026-12-26-rose/README.md) below a
  bridge. The rim triangulates, with two/one/two intervals at
  y944/976/1008. Foreground light still screens both ink and cloth.

## What the readers could distinguish

The open read saw a tighter, upright figure, angular fringe and parallel
hair. The three verified 128-square windows start at (864,480) over
sleeve and locks, (672,160) over the right eye and fringe and (896,672)
over hair and arm. The reported cape there is unsupported.

Independent native pairs in opposite order: first weakly preferred
1342 for the lower-left overlap, second tied. Both called the drafts
more upright with narrower, less alert eyes than the teacher. Neither
reported a clearer gesture. This comparison tests the package. It does
not establish an effect of a particular mark or isolate light colour
from contour. The control stays.

Two scoring readers located the field sample (127,204,191), x717
at both tolerances, the seated pose and upper-right head. Both first
gave shard coordinates on the draft. On explicit target verification
both confirmed its counterpart over the lower left lap. Both had
proposed removing it. Do not erase a required light. A withdrew the
C4 miss on clarification (11101 to 11111). B corrected B5 (111101
to 111111) but put the hand at x627–697, y622–700. These are blouse
panels. Actual palm spans x794–854 and y834–876. Keep the observation
in [raw checklists](checklists.txt) and discount its anatomical claim.
Both missed E6 despite measured grip overlap. B originally counted
four of five as 4 on C and D. Applying the anchors gives:

|Read|A|B|C|D|E|F|
|---|---:|---:|---:|---:|---:|---:|
|A|4|5|4|3|4|5|
|B|4|5|3|3|4|5|
|Mean|4|5|3.5|3|4|5|

Dropping the disputed B3 from B gives B4.5 overall. Even ignoring
the disputed shard completely leaves D below four. The [teacher
control](../2026-12-26-air/README.md) had the same D miss. Keep the
gate and seek a readable pose with deliberate finger grouping.

## What distinguishes lowered gaze from sleepy eyes?

At x633 the sustained dark band over the far iris spans y248–255 in
the teacher, 254–261 in liftrim and 255–262 here. At x735 the near
band ends at y253, 260 and 261–262. Both thresholds in read.py agree
within one. At x764 the difference shrinks to three. The centre is
low relative to the corners. Pigment runs can include hair or pink
returns and do not measure the opening on their own. The pupils moved
down about three units while the central upper lid also moved down.
Separate a **raised central vault with fixed canthi** from where the
pupil looks. Reserve the aperture first, then let lashes and fringe
wrap around it. The measured discrepancy and two reads weaken the
assumption that lowering both communicates shyness.

## Rebuild

From project root with a fresh destination:

    m=docs/evidence/2026-12-26-gesture
    bash "$m/replay.sh" /tmp/gesture1341
    bash "$m/pose.sh" /tmp/gesture1341
    .venv/bin/python "$m/read.py" image.jpg /tmp/gesture1341/check1/draft-fullres.png
    .venv/bin/python scripts/portrait_scores.py <"$m/checklists.txt"

The source overlay includes the seven modules added or changed since
A-full-figure-v2. Historical patches are no longer required. Before
the intervention the staged parent repeated liftrim SVG and report
bytes. Repeated candidate SVG and reports (excluding output paths)
matched without a teacher. 23,523 faces, no missing or undeclared
objects. 11 tests in 221.182 s. Nine head orientations preserved lash
support and full pupils and highlights without visible pigment leaks.
Guide, clearance and lock contact checks passed. Two external checks
matched native bytes. SHA256
9e4fdca0f2f122fc2fb0a17779a580482ff230abfd507e7e10f3d00dc5d6d13d.
F1 .348, colour distance 32.5, coverage .795. Optional similarity
unavailable without torch and open_clip. No promotion.
