# One warm light, two exits · 26 December

[The third crop](../2026-12-26-read/README.md) looked like an inked
fold across a pink ribbon. It falls over teal skirt, with a screen
light on top. Keep the entire figure, the cool crossing and every
gradient fixed. Can a different direction of fall or a narrowing
of the last fold recover the warm exit?

## Section first

For the rose rim, the inner valley before the final flare defines
the height of the hinge. Below it plunge moves each section left
by its drop, keeping its width. Pinch contracts each section about
its own centre, linearly reaching half width at the bottom. Cascade
combines both. The two transforms commute when the centre travels
with the section. All preserve the number of intervals in a row.
The polygon samples the bend at 24 subdivisions and both limits.

That invariant exposes a mistake in the question. The previous
R minus G threshold could lose amber as it approached yellow.
Include both colours by requiring R above 170 and B above 100,
then check with R above 190. Keep runs of four or more samples
between x220 and x609. The [prism work](../2026-12-24-prism/README.md)
had already noted a break near y990. Follow both sides of it.

|Teacher row|First warm interval|Second warm interval|
|---:|---:|---:|
|944|290–420|460–527|
|960|296–421|430–532|
|976|302–541| |
|992|309–388|411–550|
|1008|317–365|427–557|
|1016|321–353|434–561|

The gap above the bridge closes toward the bottom. Below the
bridge a new gap opens in the opposite direction. A wider light
can still miss both. Forklight carries the outer bank along its
own tangent to a rose point, folds back to a cleft, then opens
to the amber foot. The upper valley and shoulder turn towards
the bridge. Round the whole rim with the original tangent rule.
All points come from existing folds and the light's width.
One closed contour, no overlay, no cut in the skirt. This is
a camera-plane light. The colour axis stays on the old anchors.

|ID|Version|Warm runs at y1008|F1|Colour distance|Native SHA-256 prefix|
|---|---|---|---:|---:|---|
|1211|hipgrain|390–553|.330|35.3|807de3f23f4d|
|1231|plunge|324–488|.331|35.7|cf61426adf82|
|1232|pinch|423–520|.330|35.6|465f2a1ee386|
|1233|cascade|358–455|.330|36.2|4290d798c03c|
|1234|forklight|315–361 and 428–556|.338|34.5|1ccfc35f1265|

The alarms were recorded after construction. On the fork the
two thresholds give the same interval counts across all six rows.
At y944 the opening starts at x432, still farther right than the
teacher's x421. The combined change tests the folded shape as a
unit. It cannot identify a preferred corner radius.

## Checks

No proper transverse crossing of the rose rim in any version.
Remove the rose path's d attribute and the parsed SVGs agree.
Above y942 in the first three studies the horizontal intersections
agree within .001 at quarter units. Subdivision leaves a small
raster difference above the hinge (36 samples, largest channel
difference 11). The fork preserves native RGB above y900 exactly.
Its separate image-free rebuild repeats the SVG bytes and report
apart from the output path. 23,355 faces, no missing or undeclared
parts. Each new plate has matching native PNGs across two checks.

## Independent observations

Single five-image reviews reported stiff pose, simplified hair and
cloth, and lost warm colour. Plunge and pinch include (512,960),
cascade includes (448,960), both over skirt and underskirt. Pinch
still includes (320,960) on teal skirt. The reported shoulder at
(0,768) is cream fold and skirt. Forklight also samples (896,512)
at cuff and hair and (960,704) at falling locks and arm. Neither
hair nor arm changed.

Warm arc pairs at twice native scale, order 1232/1234/1211/1233/1231
and reverse, split. The first grouped cascade and plunge. The other
grouped pinch and forklight with a slight preference for pinch.
Both noted hard turns. Pinch actually ends short of the teacher's
right extent at y1008. The complete five-way whole read tied all.
Discard another that hit the image limit. A fresh whole pair in
order 1234/1211 chose 1234 for head and hat, which are identical.
The reverse tied. Keep forklight for the two exits. No demonstrated
whole preference.

## Whole-figure gate

All three readers first found RGB 127/204/191 at (100,420), rightmost
x717 at both tolerances, seated figure on the right, head above and
salmon shard over the lower mass. They saw the native target, draft,
whole pair and rubric. The third read adjudicates only D.

|Reader|A|B|C|D|E|F|
|---|---:|---:|---:|---:|---:|---:|
|55a|5|4|4|2|5|4|
|55b|4|5|4|4|5|4|
|55c|4|4|4|3|4|4|

Neither first reader saw dead eyes. After removing an unwarranted
deduction for expression, the first accepted framing and pose, the
second still found the torso upright. Reader 55a saw finger divisions
but an unclear hand, and scratch-like nose and mouth. These two D
misses give 2 on recount. Reader 55b located the hand crossing the
skirt at x790–870, y830–900 and withdrew an E deduction. The original
claim of a flat teacher field failed a 9×9 median check by both readers.
At y630, x100 to x540, teacher red drops from 170 to 124, draft from
157 to 128. Both retained F4 for a simplified major shape. Reader
55b counted six presences despite that simplification, which would
give 5 under a strict count. Retain the more conservative reported
4 and record that ambiguity. Neither reading resolves D.

Both primary readers wanted a less frontal, alert face. The third
readable-feature count is four of five, missing the hand. Three
readers give D2/4/3, median 3. Two independently miss hand clarity.
Record A4.5 B4.5 C4 D3 E5 F4 with D adjudicated. No pass, baseline
change or presentation. The third reader prioritised hand and lap.
These fresh scores cannot attribute changes in face or limb readings
to a light well away from either.

## A separate cue to test

The [globe study](../2026-12-25-globe/README.md) found a bright
lower island near the near iris. Inspect both eyes. At all channels
above 240 the teacher has a 3×3 box at (624,283) and a 6×4 box at
(719,287). Both retain a core above 245. The draft has a 3×6 box
at (630,266) and a 5×6 box at (725,262), both above the pupils.
Neither survives 245. At 235 some bright areas join the sclera.
This does not establish an extra highlight. Test the **distribution**
of light about the iris at fixed pupil, gaze, opening and hair.
Distinguish moving the upper reflection from returning light on
the lower boundary. Require neutral expression reads before inferring
a direction of gaze. Do not tune against pixel thresholds.

## Reproduction

From the project root run
`bash docs/evidence/2026-12-26-rose/replay.sh "$(mktemp -d)"`.
The study reused hipgrain. Each new isolated build passed 11 tests
in 214–219 seconds. The contextual alarm is unavailable here because
the interpreter lacks torch and open_clip.
