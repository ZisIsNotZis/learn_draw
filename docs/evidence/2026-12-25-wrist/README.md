# Reading the hand at the hip · 25 December

[Winglap](../2026-12-25-cheekturn/README.md) left the hand and
skirt crossing uncertain. Can the hand read at rest without needing
a conspicuous grip? The [finger and cloth controls](../2026-12-25-grasp/README.md)
already varied finger grouping, the light arc and the response of
the edge. Keep all three fixed.

## Unprompted windows

One fresh reader per native window described the action. Teacher
1186 saw a descending arm with the lower part obscured. Winglap
1187 saw curved fingers resting on or grasping something. Including
the cuff, 1189 saw the teacher sitting or leaning with the hand near
the lower body, partly hidden. 1188 followed the draft forearm from
the sleeve down to a hanging hand at the hip. No reader could name
a definite action. The wider crop also includes more clothing.

## Vary the heel and the thumb separately

Place the inner wrist bank approximately over the free cloth edge,
keeping wrist height, elbow and knuckles. This should reduce the
projected change of direction from forearm to palm but risks losing
contact. Independently replace the two straight sides of each thumb
bank by one quadratic through the same root, bend and tip. The
control is twice the bend minus the mean of the endpoints. Both
banks share the same parameter and interpolate depth too.

| Plate | Study | PNG SHA-256 prefix | Edge F1 | Colour distance |
|---|---|---|---|---|
|1159|winglap|9d7c7f2ebea9|.324|35.4|
|1190|heel|944eb97a690f|.318|35.6|
|1191|roundpad|c13a31a7ec3c|.324|35.4|
|1192|cupped|b42ea7408c1e|.318|35.6|

Last two columns are alarms. The elbow to wrist to knuckle turn
falls from 77.0° to 66.3° when the wrist moves. The thumb tip comes
closer to the index base (32.2 to 22.6 units), while index tip
distance changes little (24.6 to 23.5). At rest the palm covers
376.56 square units of cloth in roundpad and 76.81 in cupped.
The cloth hides 137.96 of the index in both. Both wrist positions
clear the arm crossing and orientation tests over eleven chest
turns and eight additional hip shifts. Each trial passes the nine
hip checks for cuff, wrist, digit topology and contact in both
directions.

The [older pen test](../2026-12-24-selvedge/junction.py) expects
exactly three visible skirt runs. All four studies have four at
rest, including a short segment above the wrist. Under hip shifts
the count varies between three and four. Measure the minimum distance
between every visible pair of stroke segments less the two pen radii
without assuming a run count. Roundpad and winglap leave at least
0.669 units between thumb and skirt across nine positions. Heel
and cupped touch at all nine (at rest the pens overlap by 1.484
and 0.438 units). This is a projected ink junction at the wrist.
The little finger stays at least 2.85 units clear throughout.

## What readers could distinguish

All three five-image checks noted broad hair and simplified folds.
Report crops match winglap byte for byte. The first (0,768) shows
the skirt edge, the second (896,512) the cuff and hair, and the
third (320,960) rose light over the skirt. A supposed bow ink
crossing in the third cannot be located on the bow.

At 2× in opposite orders both readers 1193 and 1194 tied roundpad
with cupped first for hand shape and contact. They saw finger
differences, although roundpad changes winglap only within
[787,822) × [833,882) at the thumb. The fingers stay fixed.
Both whole readers 1195 and 1196 tied all four. Carry roundpad
locally for its curved thumb and preserved palm contact. Keep
winglap for comparison. Do not attribute a change in whole pose
to this edit.

## Whole review and decision

Roundpad PNG SHA-256
c13a31a7ec3c3de40e3d692863b13fffc312080d0a603eca043b352e0f1e3f82.
Two fresh readers had the target, native draft, whole pair and rubric.
Both first reported RGB 127/204/191 at (100,420), x717 at ±20 and
±25, a seated subject on the right with the head above and a coral
shard across the lower left. 1197 confirmed the largest component
areas 115772 and 122053 when asked to disambiguate the sample.

|Reader|A|B|C|D|E|F|
|---|---:|---:|---:|---:|---:|---:|
|1197|4|4|4|4|5|4|
|1198 after locating limb|4|4|4|3|4|4|
|Mean|4|4|4|3.5|4.5|4|

1197 withheld the proportion item on recount. Both arms and the
compositional shard were accounted for. 1198 first scored B3 and
F3. Asked to locate a perceived leg, the reader traced it from the
right cuff to the fingers near (840,890) and withdrew the phantom
limb deduction. The hidden arm remained uncertain. Five style
items counted on review. Forearm at y825, thumb and palm at y850,
and fingers at y875 agree with the revised location. The second
reader still found eye scale and alignment weak. The first saw
a less downcast expression. D misses four again. The differences
from winglap are within one checklist item per axis and use new
readers. No whole advance or promotion.

Both prioritised a broader seated lap. 1197 suggested lowering it.
1198 saw a large pale skirt where a dark mass should anchor the figure.
Check the direction before moving a support. At y780 two sustained
cool dark spans in the teacher (x422–456 and 730–757) are missing.
At y820 only one of three remains. At y900 the right spans already
agree closely (757–844 and 763–845). These observations survive
both channel limits in lap.py. Light and folds interrupt such runs.

**Later check.** The [colour separation](../2026-12-25-laprise/README.md) identifies the two dark spans at y780 as navy like the trim. The depth query below still describes what lies behind them.

At y780 the bound facing owns both missing spans. Omit it in the
depth query alone. The right span reveals dark train, but the left
reveals the cream fold. At y820 the dark train already lies beneath
both central and right spans. A lower or wider outer silhouette alone
cannot change this ordering. Test how high the train becomes visible
behind the facing, separately from how far the cream fold turns in.
Keep the hand and bottom boundary fixed.

## Replay

Run `bash docs/evidence/2026-12-25-wrist/replay.sh "$(mktemp -d)"`
from the worktree root. All three builds ran without image.jpg.
Each passed 11 tests and repeated native PNG comparison. A second
roundpad build produced identical SVG bytes. Its JSON differs only
in the requested output path. The optional similarity alarm is
unavailable because the project interpreter lacks torch and open_clip.
