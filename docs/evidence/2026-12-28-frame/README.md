# Frame · separate gaze from head direction

From the root, run views.py with [Thread](../2026-12-28-thread/README.md)'s
plate directory and a new directory. It checks the native hash and copies
three unscaled regions of the check pair. No region goes into the drawing.
Two independent readers per window, opposite orders. Ask for gaze,
expression, head direction, uncertainty and the biggest difference.
These are diagnostics. No scores or baseline changes from windows.

| Window | Draft / teacher | Draft first | Teacher first |
|---|---|---|---|
| Eyes | 51 / 76 | draft more centred, maybe up | draft lower, drowsier |
| Head | 83 / 32 | draft more frontal, teacher more alert | draft more frontal, eyes half-lidded |
| Upper body | 28 / 65 | similar gaze leftward but teacher more turned | draft more frontal, teacher more downcast |

All four readers with a head outline recognised a stronger turn in the
teacher. The shoulders are unnecessary for this judgement. No agreement
on gaze height. The samples are too small to infer a population effect.
A pupil shift cannot explain every observation.

## Test the reported locations

Run relation.py on image.jpg and the native drafts. In the teacher the
green centres lie 7 and 11 pixels left of the rose centres. In Thread
the distances are 6 and 9. The largest difference is in the light
intervals around the irises. Under both colour cutoffs the teacher
has a second pale island exceeding 60 samples in the far orbit. Thread
has none. The near nasal white is only 31–32 high against 40–42.
At y282 banks.py on Thread's repeat.svg places far temple hair up to
x624, lower lid to 626 and then pigment. Both hair and lid matter.

The warm interval at y304,334,354 has midpoints 696,682,702 in the
teacher and 688,691,694 in Thread. The centre of the exposed cheek
travels inward then out in the teacher. This measures skin between
locks including short interruptions, not actual jaw geometry.

## Frame

From root run bash docs/evidence/2026-12-28-frame/replay.sh NEW_DIR.
Starting with Thread, let the lower lids cup the left banks of the
irises, open the resting upper lids and ease the far temple toward
the wind. Keep the skull and paired pupils. Delay the near curl's
release until below the eye and deepen the bend. Restore Opening's
separate nape curl and raised rear brim. Keep the far cuff and blue
fork. Relax the pink tail, carry the two hidden compression strokes
on the outer cloth following Pen, distinguish knot and train creases,
soften the horizon. Only the whole package is judged.

The two new release strokes survive depth clipping. At y282 x624–627
now belongs to the far white. The second pale island has 69–73
samples. Near nasal height 41–42, but centre y267–268 vs teacher
276–277. Warm midpoints 699,686,699. A closer correspondence here
does not prove expressive success.

Native SHA-256 b0555ee25bfb2ac6db7f60285d50f5e312943c2404c7433f470fb5b28f188523.
Edge .445 and colour 26.9. Report panes start at (960,640), (576,576),
(960,960). Only the native frame shows the face. Before the ink changes,
Opening comb (27), Look independent actions (27) and Sclera visibility
--strict (81) passed on the new head. Geometric checks, no preference.

## Whole-figure verdict

Isolated replay 10m58s, 11 tests in 331s, repeat SVG and native images
matched. The same 28.8 average forearm width survives. The panel and
hand overlap counts match Thread. The hand crossing concerns the palm
and thumb, not all four fingers. No central hand. Region 2 is at the
cuff and blue fork, not the hand. As in Thread the sky wash objection
is perceptual. The original sky also varies with height.

All calibrated at 127/204/191 and x717 twice, seated right, angular
colour across lap. Both main readers credited hands, both rejected
eye alignment and expression, A alone accepted nose and mouth.
Both saw related blue, mint, pale cream, pink and navy. Neither
credited cel treatment or mid-frame organisation. A cited unsupported
crossings without locating them. B and C traced sources, C found the
lower contour hard to read through light and the cheek lock too broad.
All three saw a more frontal face. Reopening the white and bending
the cheek interval did not suffice. Do not promote.

    .venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-28-frame/checklists.txt
    A 4 5 2 3 4 2
    B 4 5 4 2 4 2
    C - - 4 - - -
    4 / 5 / 4 / 2.5 / 4 / 2

The direction judgement survives several poses sharing the same
narrow range of yaw. The windows do not prove which single cue
controls it. Test whether a plainly distinct orientation can be
read before choosing more subtle parameters. The restored eye gap
does not justify replacing the old expression.
