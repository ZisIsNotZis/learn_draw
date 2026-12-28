# Pitch · how far can the sitter turn?

[Frame](../2026-12-28-frame/README.md) produced an observable cheek
turn without a convincing change in direction. Test yaw at fixed
head size, with an additional nod and roll as a competing explanation.
Do not change the camera, gaze setting or shoulder for the comparison.

## Construction

Use bash docs/evidence/2026-12-28-pitch/pair.sh FRAME_PLATE NEW_DIR.
Set PYTHONPATH to NEW_DIR/.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
and FRAME_PLATE (colon separated). Run validate.py --strict with
.venv/bin/python -B. To see the old failures run rings.py with
FRAME_PLATE in both places instead of NEW_DIR. The original
far lid self-intersects at all tested yaws ≥39°. Beyond that the
inner parting doubles back and the forehead shadow can cross the vault.
Let the cheek return follow the cup of the eye, slide the part toward
the receding temple, and ease the forward reach and slope of the
visible vault. This is a drawing convention for a rounded forehead.

The 30 combinations of yaw 32/39/42/46/49°, nod 12/18°, roll −7/−2/5°
passed triangulation, globe containment and exposure, face support
samples, winding of both locks and ear loop, and hat intersection
checks. No general claim about intermediate angles. The neck meets
the same jaw arc and collar. Brim stays fixed. A camera test with
a turning head inside the brim cannot validate an independently
moving hat.

## Native upper-body test

Cull triangles and marks whose bounds miss the padded view before
the usual depth test. No mask, reference access or hand cuts. Keep
the original 1024 canvas for draw check, then read only the native
window from (405,0) to (1024,505) exclusive. On the unchanged Frame
control 95 of 312595 pixels differed from its full build by at most
one channel level. Alarms below include the omitted lower half and
cannot be compared with finished drawings.

| ID | Yaw / nod / roll | Edge | Colour |
|---|---|---|---|
| Control before repairs | 32 / 12 / −2 | .358 | 48.6 |
| 61 | 32 / 12 / −2 | .358 | 48.6 |
| 38 | 49 / 12 / −2 | .345 | 48.9 |
| 75 | 49 / 18 / −7 | .343 | 49.3 |

Two unaided reads in order 61/75/38 and reverse, then teacher 24.
A ranked the turn 24 > 38 > 75 > 61 and B 24 > 38 > 75 ≈ 61.
Both preferred 38 on direction and expression. A saw compression
of the far eye, B still saw a slight turn. Both cited the shift of
the face centre. A noted pink through the bangs. The brim shadow
is rose. Neither reported a clear anatomical break.

## Complete drawing

Run bash docs/evidence/2026-12-28-pitch/replay.sh NEW_DIR from root.
Carry 38 into the seated action, releasing yaw toward 29° with the
opening smile. The nine-step Acting range and Thread lip and nose
checks passed. Use flat sky and swell. Hold colour inside facets
of the warm and cool reflections, then lay the depth-tested pen
over them. facets.py confirms ten skirt paths have vertices within
a reflection, all five lights precede the pen and all changes of
gradient colour occur at coincident stops. This does not measure
perceived contrast.

Native SHA-256 5cd0c357b15dcdfb77e3257cb74c45196a8399f4c58c84d4486bef283c868920.
Edge .440 and colour 30.1. Patches at (704,256) and (576,256)
cover the eyes. The second pane (960,640) shows the edge at right.
The enlarged yaw shortens the projected span of the green pupil
centres to about 72, against 95 in the teacher and 93 in Frame.
The nose also moves left. Do not infer an ideal yaw from this.

## Why stop increasing yaw

Both calibrated readers identified the sitter at right and lower
angular colour, RGB 127/204/191 and x717 twice. A confirmed position,
overlay and combined E6 on follow-up. A still saw the head and
upper body as too frontal. B saw sideways attention and a distracting
sharp overlay. Both credited the flat treatment and the palette,
hands, shoulders and contour. Both rejected eye size/alignment,
nose and mouth as a pair, background shapes and mid-frame detail.
The nose path exists around x642, y317–322, left of the older study's
measurement window. A's claim of fingers crossing the lap is only
supported for the palm and thumb (110 and 422 samples). The central
panels stop on the belt. Neither credited E6.

    .venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-28-pitch/checklists.txt
    A 4 5 5 2 4 3
    B 5 5 5 2 4 3
    4.5 / 5 / 5 / 2 / 4 / 3

Replay 9m06s, 11 tests in 280s, duplicate SVG and PNG agreed.
Retain Return. No promotion.

The two orbit centres share depth. Under orthographic projection
their distance is exactly 1.38 times head radius times cos(yaw).
The coupled gaze displaces them together. At 32/39/42/46/49° the
mean vertices of the two pupil outlines are 92.44/84.71/81.01/
75.72/71.51 apart, all within .02 of that chord. Further rotation
necessarily compresses the eyes at fixed scale. Test a drawn
three-quarter convention with the eye band kept wide while the
face centre and far temple turn. The chord alone says nothing
about matching expression. Use the native window before a full build.
