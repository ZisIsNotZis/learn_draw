# Carrying the dark skirt over the knee · 26 December 2026

The [last sections](../2026-12-26-turn/README.md) suggested two
independent errors. Does the pale facing extend too far over the
kneecap? Does it pinch too sharply at the tip of the turn below?
Vary each width as a fraction of the bolt. Ease back to the original
breadth towards the waist over one hanging turn. Keep the dark train,
apron, binding, hip and outer edge of the facing fixed. The tip carries
a tension line, so moving it also changes the line on the train.

|ID|version|crown / throat|edge F1|colour distance|native SHA256 prefix|
|---|---|---|---:|---:|---|
|1273|boundhem reused|.33 / .05|.344|34.1|1987551a38d7|
|1281|drawknee|.14 / .05|.345|33.8|d7645641e29c|
|1282|looseturn|.33 / .08|.346|34.1|da24fb806135|
|1283|kneesweep|.14 / .08|.346|33.6|cc023351f00b|

## Separate a missed sample from a missing fold

First run of five teal pixels between y735 and 940, after strokes:

|version|x75|100|125|150|175|200|225|
|---|---:|---:|---:|---:|---:|---:|---:|
|teacher|887|858|836|821|810|800|793|
|boundhem|867|851|838|830|824|820|818|
|drawknee|866|846|829|816|806|799|795|
|looseturn|—|872|855|843|834|827|824|
|kneesweep|—|870|850|832|818|806|799|

The first change lifts the upper edge while the tip stays at x47.28.
Only the facing and train fills and two strokes change. The second
moves the tip to x73.11. The compiled visible train at x75 still
spans y892.49–895.23 or 892.42–895.23 before ink, too short for the
colour test. In six of 25 poses per wider throat the corresponding
station (122 units left of the far knee) falls outside the turn.
The two blue reverses survive. At y1020 the rib between them spans
57.9–78.2 in both narrow throats and 60.3–81.0 in both wider ones.

The rail check compares grids across all four builds at each of 25
far knee positions. The three fixed sheets and facing's outer edge
match exactly. The loaded edge runs monotonically to the tip and the
two returns stay apart at shared row stations. Each new build clears
the same 25 sampled poses for transverse intersections involving the
train, facing or either return against the lower assembly, arm and hand
(12,554 triangles). No inference about unsampled poses.

## Blind reads

The single reads all found rigid right hair and simplified pose or
clothing. Head size reports disagree. 1281 and 1283 report squares
start at (896,512), (960,640), (960,704) around cuff, arm and hair.
1282 starts at (192,768) then (896,512) and (960,704). The first
owner window there contains facing, train and underskirt. Its reader
found a blunt meeting of pale and dark cloth.

Both orders at (0,694,455,330) chose 1273 and 1281 together. Both
found that the other pair starts the dark skirt too far right and
that the preferred pair still lacks the arch and smaller pale folds.
Both whole reads tied the four for pose and framing and found an
upright torso. Retain 1281 for the steeper arch with the original
tip. There is no demonstrated whole improvement over 1273.

## A separate issue below the cuff

The [earlier fork](../2026-12-25-fork/README.md) opened the lock
above the cuff. At y505 the current control still has a single
blue run x863–905 where the teacher has 865–877 and 890–916.
That experiment kept the lower tail. Below the cuff the problem
changes. At y690 the teacher shows blue 925–946 and 991–1005
versus 946–956 and 966–987. At y735 the teacher has 951–999
and 1006–1023 versus 968–989 and 1012–1019. At y755 the teacher
joins across 967–1023 while the draft has only 979–1007.

Runs can include strokes, shadow and blue cloth. Separately, grid
sections in drawknee put the rear sheet and shade at x1014–1018
around y735. Both end by y742. The underlock spans x980–1006 at
y755. There is no second sheet there to join. The teacher's third
run near y640 and the junction at the frame are not explained
by an early fork alone. Test the lower turn and breadth independently
while holding the shoulder and cuff stations fixed.

## Replay

From the root run `bash docs/evidence/2026-12-26-knee/replay.sh /tmp/knee-fresh`
using an unused directory. Each isolated new build passed 11 tests
(203–213 seconds per suite) and two external checks with identical
native PNGs. Both drawknee and kneesweep rebuilt without the teacher,
matching SVG bytes and build reports after the two path lines.

## Whole score for 1281

Both independent readers verified the seated subject at right, head
high, coral shard over the lap and RGB (127,204,191) at (100,420)
with the component reaching x717 at both tolerances.

|reader|A–F counts|A–F scores|
|---|---|---|
|60a|4/4 6/6 5/5 5/5 6/6 4/6|4 5 4 4 5 3|
|60b|4/4 5/6 5/5 5/5 5/6 5/6|4 4 4 4 4 4|
|mean| |4 4.5 4 4 4.5 3.5|

60a saw the crossing, questioned gradients and found the head and hat
heavy. 60b initially reported an extra bare leg. Tracing it from the
cuff through the wrist to the fingered hand resolved B to 4. The far
arm remained unclear. 60b confirmed all five D items on recount but
missed the crossing in E and the wave shape in F. Both found the
expression less shy. No contested axis remains. F is below the gate.
Differences from the previous pair cannot establish a change in the
hand or expression, which are identical. Baseline unchanged.
