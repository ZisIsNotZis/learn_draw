# Where the far arm meets the spread of the lap · 25 December

The [waist wing](../2026-12-25-farwing/README.md) restores the teal
beside the elbow but loses it at the lap. Is the interruption caused
by the wing ending or by the pale edge taking over?

## Follow the edge

In the compiled waistwing, trace the first opaque figure surface after
the wing. At y680.5 it is the far arm beginning at x585. At y690.5
the arm begins at 584 and the cream facing takes over at 600. By
y700.5 the facing is the first surface at 583. From here to the knee
its outer edge follows the same projected stations as the train, with
.015 depth separation. At y740.5 the facing starts at 541, and the
apron at 565. A front layer can interrupt the strip even when the
wing continues behind it. Extending the wing alone would add colour
on its outside, leaving the inner boundary in place.

## Move the common turn

In the existing model, a share of the cloth's height above the knee
line is taken up as it leaves the waist. Let t run horizontally from
the far waist to the near knee. Before the original smoothstep, map t
to 1−(1−t)ⁿ. Earlier settling should allow more far arm to show before
the facing sweeps left. Apply this to the drape shared by the train,
facing and apron, leaving the waistband, arm, bow and knee supports
alone. Compare both with and without the far wing.

|Power|Facing y at x≈569|At x≈550|Changed triangle signs, nine hip poses|
|---|---|---|---|
|1 · control|713|732|0|
|2|731|753|0|
|3|745|762|27 facing, 13 train, 2 apron|
|4|753|765|95 facing, 76 train, 52 apron|

Reject 3 and 4 before rendering. Sign checks compare against original
triangles and include new degeneracies. The facing and train retain
their shared projected edge, and the binding starts on the apron rim.
At the same nine positions, test for transverse intersections on
the far side between the knee and waist, above hip level. Neither
control nor power 2 shows a crossing among the selected lower cloth,
far arm and wing triangles.

## Results

|Study|Turn|Wing|F1|Distance|
|---|---|---|---|---|
|1137 seaglass|original|absent|.325|35.5|
|1152 waistwing|original|present|.324|35.4|
|1158 earlylap|earlier|absent|.326|35.5|
|1159 winglap|earlier|present|.324|35.4|

With the new turn, at y700.5 the arm occupies x583–591 before the
cream facing begins. At y710.5 the last two units of arm remain.
At y740.5 the wing reaches x560 instead of 540. The teacher has
a run near teal from x543 to 569 at y740 (RGB tolerance under 15).
Winglap shows x538–558. Waistwing has no run of five there. The
wing is exposed farther down, though still broad near the top.

The two turn comparisons affect only [485,754) × [687,791).
The far arm fill and lines, knee rim, one pull and two pale fills
change, plus the exposed wing where present. Adding the wing only
changes its own fill and strokes. Its margin behind other candidate
surfaces stays .02547 in the nine yaw/hip checks.

Both single readers raised head and hair differences, simplified
clothing and folds. The windows with margins start at (0,736) on
cream and train, (864,480) on hair and cuff, (288,896) on train
under rose light. No shoulder in the first or bow in the third.

At 2× in orders 58/52/37/59 and reverse both chose 59. One saw a
lower-left flow but a wide teal mass. One still saw an upright
stack. Whole 52/59/58/37 and reverse both tied, describing a more
frontal and upright figure. Of two independent draft-only readers
of 59 one followed the upper curl. The other followed the right
torso edge from shoulder to waist, with the opposite edge in support.
Their approximate points (795,402), (752,699), (625,435), (579,700)
lie on back hair, waistband, left collar and wing respectively.
Retain winglap for local continuity. No whole promotion.

## Does the long curl account for the pose?

Give each of six fresh readers just the native right portion of one
picture, x435–1023, all rows. Ask about posture, orientation, weight,
visible cues and uncertainty. The crop removes most of the curl but
also removes the far end of the lap. It cannot isolate the curl alone.

|Frame|First reader|Second reader|
|---|---|---|
|1164 teacher|Seated, nearly vertical, slightly left, possible arm support|Seated or reclining, torso nearly vertical, head left and low|
|1165 seaglass|Nearly vertical, slightly left, seat unclear|Seated or leaning, diagonal down-right, hand support unclear|
|1163 winglap|Nearly vertical, slightly left, standing or sitting unclear|Seated or half seated, nearly vertical, slightly left|

All four draft readers described a largely frontal face with a slight
left turn. Neither teacher reader established a support surface.
This weakens the case for more trunk tilt. The [older body windows](../2026-12-24-gesture/README.md)
also distinguish the turn of the face from the tilt of the torso.
Next compare the perceived turn with the hat and the shoulder frame
present or absent, holding the face fixed. Avoid inferring a change
in skeletal angle from a difference in whole composition alone.

## Replay

The two new frames repeated full PNGs byte for byte. Both builds
ran without the teacher. Their 11 tests passed in 159.653 and
164.640 seconds. Native panels were checked against both sources.

```sh
r=$(mktemp -d)
z=docs/evidence/2026-12-25-lapedge
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in seaglass waistwing earlylap winglap; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v" || exit 1
done
for v in waistwing winglap; do
    export PYTHONPATH="$r/$v/$p:$r/$v"
    if [[ $v == waistwing ]]; then "$py" -B "$z/probe.py"; fi
    "$py" -B "$z/cross.py"
    "$py" -B docs/evidence/2026-12-25-farwing/proof.py
    "$py" -B docs/evidence/2026-12-25-grasp/shoulder.py "$r/$v/$p/artwork.svg" "$r/$v/check1/draft-fullres.png"
    unset PYTHONPATH
done
bash "$z/pairs.sh" "$r" "$r/plates"
"$py" -B "$z/verify.py" "$r" "$r/plates"
"$py" -B "$z/window.py" "$r" "$r/plates"
```
