# Turning the palm against the skirt · 25 December

[Hipgrain](../2026-12-25-pocket/README.md) widens below the wrist
before the fingers separate. Does the thumb stand away from the
index, or does the palm present its full width to the viewer?
A narrowing that helps should preserve both the turn at the wrist
and a readable fall of fingers onto the skirt.

Hold the cuff, arm, skirt, lighting and digit trajectories. Cross
drawing the thumb in towards the index with turning the knuckle
arch away. A horizontal contraction alone reversed a palm triangle
at the resting pose. Discard that construction before rendering.
Instead preserve each transverse rail's slope and foreshorten both
projected components by the cosine of its turn, about the index bank.
Recede in depth along that rail and interpolate each digit root
across its two endpoints. The wrist stays fixed, the middle turns
30 degrees and the arch 60. This models a progressive change in
projection. It does not preserve rigid lengths in world space.

| Plate | Construction | Pale span at y850 | F1 | Colour distance | Native PNG prefix |
|---|---|---|---:|---:|---|
|1211|hipgrain control|790–836|.330|35.3|807de3f23f4d|
|1222|rollpalm|790–830|.328|35.3|10fd81f4fa16|
|1223|foldthumb|793–836|.330|35.3|119ff972ab52|
|1224|cuppalm, both|793–830|.328|35.3|eacd6f80bfae|
|1225|thenar, continuous heel|801–830|.329|35.2|fbc21181ec91|
|1226|softgrip, same surfaces|801–830|.329|35.2|e55253b202cc|

The teacher span here is 804–829. Reflected light can enter this
test. Rolling halves the arch span but leaves the area of cloth
hidden by the palm at 376.56 square frame units at rest. The
hidden index area drops from 137.96 to 73.74. The palm's inner
edge still bows away from the index. Thenar interpolates the
middle rail between wrist and arch and grows the thumb pad normal
to that diagonal. Cloth covered by the palm falls to 94.26 at rest
and ranges from 6.18 to 206.10 across nine hip positions. Both
directions of occlusion survive, but there is little margin.
The thumb and little finger ink both touch the binding in this study.
The outer arm, palm and little finger line stays connected.

## Separate surface visibility from ink

At rest the rolled fingers retain 37, 44, 62 and 99 percent of
their uncovered visible areas. Yet at y880 thenar has no pale run
three samples wide. Sample horizontal sections at quarter units.
Over the shared height of fingers two and three, their fills leave
space for 16.75 units of height. Including their round strokes
leaves none. The last pair loses 14 units in the same way.
Softgrip keeps the two outside banks and all tips. Removing six
interior strokes restores these intervals. Only the rectangle
[835,849) × [871,893) changes. At y880 there are two pale runs
of three samples each, still separate, unlike the teacher's
continuous 832–846. The line treatment alone cannot produce that
continuity on these surfaces.

## Independent reads

Five fresh single reads found stiff clothing, heavy hair and
unclear overlaps. Check crops at (0,768), (896,512) and (320,960)
are identical across all six plates. They cover the left skirt
and cream fold, sleeve and hair, and teal skirt where the teacher
has pink. Discard shoulder and bow locations attributed to these
crops. All actual changes lie in the hand window.

Two readers saw 1224, 1222, 1225, 1211, 1223 and the reverse at
twice native scale beside the teacher. Both preferred 1211 for
the round turn and contact. Both included 1224 next. Two others
saw 1225, 1223, 1222, 1224, 1211 and the reverse as whole pairs.
Both tied all five for pose. The extra line comparison in order
1225, 1211, 1226 favoured 1226. The reverse favoured 1225.
Both described differences at the wrist where the images agree
exactly. Neither supports a specific change to the wrist. The
changed comparison set also reversed the earlier preference over
1211. Keep hipgrain for its fold only and roundpad as whole control.
No promotion or new whole score.

## Reproduce

Run `bash docs/evidence/2026-12-25-palm/replay.sh "$(mktemp -d)"`
from the worktree root. Each build runs without the teacher.
Two external checks per new plate agree on the native PNG.
The F1 and colour columns are breakage alarms only.

## Can the lower-face report localize a defect?

One hipgrain reviewer called nose and mouth scratches. Two fresh
readers per image saw only the native 240 × 213 window at (560,195)
and identified lower-face details without a feature list. Both
draft readers located the faint nose. One could not find a mouth
confidently and the other put it at local x84. The mouth actually
starts near x113. Both teacher readers identified a short dark nose
but placed the mouth near local y174 and y177–182, much nearer the
chin than the actual y157–159. Both pairs tended to read calm or
neutral. This limits what a location report establishes about
expression even on the teacher.

features.py isolates interior connected components of three or
more samples on the green channel. At G below 215, the teacher
mouth box starts at (678,352), size 8 × 3. Hipgrain starts at
(673,352), size 9 × 2. Their minimum G values are 65 and 66.
The nose boxes start at (658,315) in both but have minima 64
and 191. A dark core is missing from the draft nose. The
[earlier nose study](../2026-12-24-rest/README.md) already tested
darkening with no consistent expression gain. Leave colour alone.
Compare intact faces with single-mark omissions at the same scale
before attributing a failure of recognition to either mark.
All five new plates passed 11 tests each (172–210 seconds per suite).
