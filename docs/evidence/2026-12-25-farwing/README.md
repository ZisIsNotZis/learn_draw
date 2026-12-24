# A broken line from the shoulder · 25 December

Two [teacher readers](../2026-12-25-grasp/README.md) followed the
left side of the dress down to the waist. Both readers of seaglass
instead followed the long left curl. Check two independent hypotheses.
The falling bow may turn too narrowly to sustain the diagonal. A
separate teal shape below it may continue that diagonal into the lap.
A single apparent contour can pass between surfaces without a seam.

## Four studies

Keep the whole figure and camera fixed. Reuse only the far side of
the [waist tie hypothesis](../2026-12-24-sash/README.md), so the
near arm opening is unchanged. Anchor its hidden end to the projected
belt centre and open it behind the arm. This tests a shape and depth
order, not the identity of the teacher material or a physical knot.

On the [falling bow](../2026-12-25-tails/README.md), scale the
transverse vector about the strip centre. Carrying a smooth expansion
to the end reversed three triangles at the notch at each of three
scales. Reject that version before rendering. Instead swell the strip
by up to 60% on its descent, returning to normal at the tip. The
terminal cross-section, tied rows and depths stay fixed. Both ends
retain reverse winding at scales .85, 1 and 1.15. Both wider variants
pass the ribbon depth, ink and collar checks.

|Draft|Teal wing|Broader tail|Edge F1|Distance|
|---|---|---|---|---|
|1137 seaglass|no|no|.325|35.5|
|1152 waistwing|yes|no|.324|35.4|
|1153 openfall|no|yes|.325|35.5|
|1154 openwing|yes|yes|.324|35.4|

Adding the wing changes just one fill and two clipped strokes in
each comparison. At yaw 26°, 31°, 36° crossed with lateral hip shifts
of −8, 0 and 8, the root remains hidden and the tip exposed. All
other candidate triangles are nearer by at least .025 in depth.

## What continues below the pink?

At y650 the teacher's blue spans x548–587 (per-channel difference
under 15 from RGB 81 115 170). Seaglass spans 554–572, openfall
551–572. At y680 the teacher has teal at 551–575, waistwing and
openwing at 540–583. At y740 the teacher still has 543–569 and
neither wing has a five-pixel run. Before lights the openwing
cross-section at y740.5 is field to x535, wing from 536 to 540,
then the cream facing. Following the teacher's apparent left edge
all the way to the lap means accounting for the facing in front.

Within [544,672)², sample the closest triangle under the falling
ribbon at half-unit intervals. These are square frame units before ink.

|Blue reverse over|seaglass|waistwing|openfall|openwing|
|---|---|---|---|---|
|Far arm|67.25|67.25|158.75|158.75|
|Puff|9.75|9.75|64.25|64.25|
|Cuff|24.25|24.25|79.50|79.50|
|Wing|0|212|0|235.5|
|Field|696.5|484.5|855|619.5|

The broader drop more than doubles blue coverage over skin. It also
changes the pink face and how much of the placket shows. Connected
blue at (570,640), summed RGB tolerance 50, spans y601–682 in the
teacher, 625–666 in seaglass and 587–667 in openwing. The extra
length appears above the turn. The rightmost terminal corner of the
study is already at (573,658) and the lowest is (550,670).
The teacher still has blue on the **right** at x573–584 at y670.
A width change that preserves the tip cannot move that corner.
[Earlier path tests](../2026-12-25-tails/README.md) found that changing
the terminal tilt alone can turn the fabric inside out.

## Readers

Three fresh single checks raised a stiff torso, lost hair separation,
clothing folds and expression. They disagreed on head size. Enlarged
windows start at (0,736) cream fold and train, (864,480) hair and
cuff, and (288,896) teal skirt under rose light. No shoulder in the
first or chest bow in the third.

In the 2× comparison (53/37/54/52 then reverse) one chose 37 over
the broad teal wedge. One chose 52 for continuity between tails.
Both found the bow too regular. Whole 54/53/52/37 and reverse tied.
Asked which line best describes the body's direction, one fresh
reader of 52 followed the left blouse edge from shoulder to waist
and one followed the outer curl. The original two readers of 37
both chose the curl. This small sample cannot establish a change in
attention. Retain waistwing for the depth hypothesis, seaglass as
control. No whole promotion.

## Replay

Each new study passed 11 tests (190–196 seconds per suite) and
repeated the full PNG byte for byte in two isolated checks.

Run in Bash from the worktree. The two enlarged panels are checked
against their source pixels. The support script checks the hidden
seam, wing depth, terminal orientation and coverage.

```sh
r=$(mktemp -d)
i=docs/evidence/2026-12-25-farwing
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in seaglass waistwing openfall openwing; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v" || exit 1
    PYTHONPATH="$r/$v/$p:$r/$v" "$py" -B docs/evidence/2026-12-16-ribbon/proof.py
    "$py" -B docs/evidence/2026-12-25-grasp/shoulder.py "$r/$v/$p/artwork.svg" "$r/$v/check1/draft-fullres.png"
done
bash "$i/support.sh" "$r"
bash "$i/pairs.sh" "$r" "$r/plates"
"$py" -B "$i/verify.py" "$r" "$r/plates"
"$py" -B docs/evidence/2026-12-25-tails/turn.py image.jpg "$r"/{seaglass,openwing}/check1/draft-fullres.png
```
