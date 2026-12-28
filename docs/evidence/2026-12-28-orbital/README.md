# Orbital band · 28 December · R1c open

[Current](../2026-12-28-current/README.md) found wider lit cheeks by the eye
and a narrower patch by the chin. [Canthus](../2026-12-27-canthus/README.md)
had tilted the lids without restoring expression. Can projecting both eyes
on an arc and changing jaw and lock together recover the turned, dipped
read? Keep skull scale, nose, mouth and body. No single-factor attribution.

Use a circular section with eye centres at ±24° and radius .69/sin(24°)
in head units. The centres retain their former chord. Add arc distance
divided by radius to longitude. Carry lateral position and depth through
skull pitch, yaw and roll. Recover near pupil longitude by inverting the
visible branch of the arc, then undo vertical bend and cheek shear. Gaze
excursion stays a common translation. Depth ordering remains planar.
Raise the far fan, drop the near corner, fill out the lower jaw and curl
the forelock inward under the eye. Lifting the whole far opening hid 0.54
square units of pupil. Restrict the lift to the upper half.

At roll −2°, nod 12°, projected canthus distances are

|yaw|25 far / near|93 far / near|
|---|---|---|
|29°|36.74 / 67.22|36.27 / 66.04|
|32°|35.87 / 69.06|34.22 / 66.51|
|35°|35.02 / 70.85|32.11 / 66.78|

The far side now contracts more as the face turns. The previous far
centre already stayed inside the face, 19.85–21.44 from the temple
horizontally at yaw 29/32/35, roll −2/4, nod 6/12. New pupil offsets
agree within 0.1 in all 27 chord tests. Nine expressions have two
iris/lash crossings per eye. Strict iris containment, eyelid independence,
curl winding, mouth, glint and inherited construction regressions passed.

Run `bash docs/evidence/2026-12-28-orbital/replay.sh .tmp/new-band` at root
with a fresh directory. Eleven tests in 198.453 s, repeated teacher-free
SVG and check PNG identical within 93. Only 36 changed pixels at x≥810 or
y≥400 between plates, max channel difference 2 there.

|ID|source|F1 / distance|native SHA256|
|---|---|---|---|
|25|Fan 27 reused|.433 / 27.4|f940d89faaf1c75c1e4b5902a8184549326cfd8f8c17f232006c26d6f101d8e4|
|93|Fan + shell.patch|.433 / 27.4|cd0f4fdaa77c3716536e18b4367f4b665627b5a0f6adb235a260f05414efa735|

## Native readings and counterexample

Three fresh readers saw one unlabelled image each with the same prompt.
Teacher: quiet, wistful, dipped and slightly turned left, gaze forward
and perhaps down-left. Fan: subdued, uneasy, nearly frontal, looking
down-left. Band: wistful or worried, turned a little left, gaze forward
and perhaps down-left. All expressed uncertainty. Only the teacher
reader spontaneously described a dip. The Band reader specifically
found the eyes almost symmetrical despite the unequal spans.

Run attention.py and ../2026-12-28-current/face.py on the teacher and
both drafts. The cheek sample counts at y335 and 360 are 100/83,
108/69, 99/84 respectively at tolerance 20. At y310 the new count
falls to 103 against 122. At y285 both drafts remain at 81 vs 67.

The near eye has a strip of white by the nose in the teacher,
x711–718 at y285, x715–722 at y290, x719–723 at y295 (half open).
Neither draft shows a run longer than two there. Run ownership.py on
both repeat.svg files. At y285.5 Fan leaves x713.5–714.6 white. In
Band the lower lid meets blue pigment at 714.3 with no white.
meridian.py on each staged source shows the raw iris starts at 713.85
at y285 in Band. Its centre moves from x732.34 to 726.93 between y265
and 295. Cheek shear affects pigment as well as the opening. The projection
worsened nasal separation despite maintaining binocular coupling.

## Paired reading

A saw 25 then 93, B the reverse. C arbitrated silhouette after location
checks. All three identified the seated subject at right, pink angular
lower shape and RGB 127/204/191 reaching x717 at both tolerances.
A noticed the narrower tilted far eye. B saw little change and emphasised
the central garment fragments. Both see navy, blue, mint, pink and cream.
Both reject the expression, layered eye read, eye size and alignment,
nose and mouth readability, hand treatment, panel crossing, wave and
mid-frame detail. B confirmed the right fingers satisfy B3, corresponding
frame crossings C5 and the joined brim D4 despite simplification.
B alone failed C4. C found no detached shape and an intentional contour.

At (735,280) the new eye pane contains rose iris. At y890 the train
meets the index near x842, followed by three separated finger sections.
The train ends x883 at y960, before the lower-right gap pane. The panel
at x680 y690 gives way to belt at y720. The far arm disappears after
y721. Do not assign a second hand at the shirt.

Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-28-orbital/checklists.txt`.
Both 5/4/5/0/4/3. D is zero by the one-item anchor. The same Fan scored
3.5 on D in Current. Neither a within-pair gain nor evidence for a new
regression of that magnitude. Preserve Fan. Before another panel, test
the globe independently of cheek shear with the full turning face.
