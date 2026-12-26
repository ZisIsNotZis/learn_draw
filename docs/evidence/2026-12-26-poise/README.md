# A seated counterpose · 26 December 2026

The [sling](../2026-12-26-sling/README.md) did not clarify the
pose. Preserve both hip and knee supports of [vault](../2026-12-26-vault/README.md).
Can a counterturn of the head against the rib cage suggest downward
attention while the near arm bears on one place?

## One wrist target, two linked segments

Use the projected pelvis-to-knee span as the excursion scale. As
the chest moves back, carry the shoulder seats, collar leaves and bow
with it. Bring the skull forward and down, taking hat, fringe anchors
and the two eye frames with it. Vary pitch, yaw, roll and lid closure
together. Both variants look farther down within the globe than vault.
This compares complete gestures and cannot isolate lid or tilt.

The old elbow was a fixed offset from the cuff. Anchor the heel
across the actual cloth edge. Intersect circles around shoulder and
wrist with radii 2.15 and 1.77 times the chest radius, taking the
outboard solution. Reject unreachable or straight singular poses.
Cut the sleeve at 63% of the upper arm. Turn flesh sections through
the bisector and retain the wrist rail as the palm root. These are
fixed projected lengths. No claim of fixed three-dimensional lengths,
force equilibrium or foreshortening under arbitrary camera motion.

|Balance|Chin|Near shoulder|Elbow|Wrist|
|---|---|---|---|---|
|−1 / 93|697,373|831,445|912,669|808,836|
|0 / geometric probe|690,379|846,445|917,672|808,836|
|+1 / 46|678,384|861,445|921,675|808,836|

At 3 balance settings × 3 chest angles × 9 hip offsets, assembled
shoulder, arm root and elbow remained collinear, segment lengths
held, the wrist seam coincided, arm cells faced forward and no
transverse crossings of the near arm with other parts were found.
Both endpoints passed the rib, grip, hair, globe and reflection checks.
Thirteen of fourteen inspected hand and skirt fills match 67 exactly.
Only the train changes after occlusion, around rows 783–833. At row
780 the visible gap between arm and cloth is 3.0 units on 67 and
93 and 6.7 on 46. At row 800 both meet in projection on every plate.

## Independent reads

The open reader for 46 saw a seated figure bracing with one arm.
93 suggested sitting or floating with a wand. Both reported heavy
hair around the face. Enlarged panes on 46 start at (864,480)
over sleeve and hair, then (672,224) and (544,224) over the eyes.
93 shows forehead and eye at (672,160), sleeve at (864,480) and
jaw and curl at (672,288). The claim that 46 moved the face right
is contradicted relative to 67. Its visible bounds moved from
x618–779 to x610–771. The two plate readers identified the seated
figure and upper-right head, pink shard, sample RGB 127/204/191
and x717 at both tolerances before seeing any drafts.

A reviewed 46/67/93. B saw the reverse order. Both initially
credited shoulder continuity while missing the second arm. Asked
to locate each connection, both withdrew C3. A saw finger-like
marks near (665,670), inside the loose blouse panel. In 46 the far
arm extends only to x624. Both found 46 more downcast. A preferred
46 overall and B preferred 93 for placement. [All three](checklists.txt)
score **4 / 4 / 3 / 3.5 / 4.5 / 3.5**. Neither identified a full
expression match. A cited gradient in the sky and wave. At x240
between y35 and 305 the teacher red channel rises by 14, the
drafts by 15. At x300 from y465 to 610 the changes are 23 and 24.
This does not establish flat teacher fields. Keep the original vote.

## The curl hides the lash, the fringe hides the brow

On 46, resolve visibility again without each entire named group.
These are exposed polygon areas in squared canvas units before ink.

|Near eye|Opening with pigment|Lash|Brow|
|---|---:|---:|---:|
|Visible|2123.72|549.70|10.69|
|Without main bangs|2123.72|549.70|10.99|
|Without three brow locks|2123.72|554.58|28.44|
|Without cheek curl|2129.02|699.95|10.69|
|Without temple fall|2123.72|549.70|10.69|
|Without all hair|2129.02|704.84|35.92|

The cheek curl accounts for almost all lost lash area. Almost the
entire eye opening already shows. Perceptual crowding is compatible
with these numbers. Increasing eye exposure by itself is unlikely
to solve it. Keep 46 for pose transfer, 67 as whole control. Address
the cheek-to-shoulder curl, lash corner and eyebrow together with
the arm silhouettes. Avoid opening a hole by deleting the curl.
Do not promote.

## Replay

From worktree root run `bash docs/evidence/2026-12-26-poise/replay.sh /tmp/poise`
with a fresh path. Run compare.py on the three artwork.svg files in
order vault, rear, forward. Run fringe.py with the same PYTHONPATH
as chain.py. Pipe checklists.txt to scripts/portrait_scores.py.
The structural probes preceded formal builds on byte-identical figure
sources. Both builds repeated SVG and normalized report without the
teacher, verified the manifest, detail panes and two native checks.

|Plate|11 tests|Edge F1|Colour distance|Native SHA256 prefix|
|---|---:|---:|---:|---|
|67 reused|—|.347|32.4|17fcfcf87055|
|46 rear|175.881 s|.347|33.6|a328ee645cf1|
|93 forward|174.081 s|.316|35.0|1d8d56529c71|
