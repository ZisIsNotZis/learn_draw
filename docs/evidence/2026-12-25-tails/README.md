# What does the falling ribbon cover?

The [earlier path study](../2026-12-24-bowpath/README.md) stopped after
lengthening the two ends. Three [later reports](../2026-12-25-fork/README.md)
independently described the same diagonal through the blouse. This reopened
the question of which end covers the clothing and where its turn belongs.

## Behind the strip

Use the same droop figure as the fork control. Split one continuous strip by
material station into wind (tip to root), tie and drop (knot to end).
At quarter-unit cell centres in [544,672)² find the nearest ribbon triangle
and the nearest other surface. Count the latter only where the ribbon wins.
Field means no other opaque triangle. For marks, test short segment midpoints
against the renderer's depth tolerance. Count projected length only if removing
the whole strip would expose the sample. These are estimates before pen caps.

* Droop covers 5624.19 square units (5624.0 at half-unit sampling, 5624.61
  from SVG slices). Of its blue 2220.44, 1458.44 is over field, 487.31 over
  the far arm, 257.06 over upper bodice and 17.63 over cuff.
* The **rose** face of drop takes 21.33 units of placket. The blue reverse
  hides 40.34 of arm contours. Wind takes 26.04 of the puff silhouette.
  No interior blouse fold reappears inside the window. The missing folds
  reported by readers cannot all be recovered by lifting the ribbon.

## Why turn and travel have to agree

The connected blue in the teacher continues down to a right-hand corner.
At y670 it occupies x573–584, while droop narrows to x547–550. The same
blue starts higher up the teacher's sweep. This suggested a fall under
gravity after an earlier sideways pull. Test the path, then the rotation
of the width vector, then both. Finally derive a coordinated turn from a
smooth lateral displacement with zero terminal velocity. Gravity is a
geometric study of that idea, with a longer drop and a separate tilt law.

| Plate | Change | Front triangles at short cut | Visible blue reverse of drop | Placket lost in window | F1 / distance |
|---|---|---:|---:|---:|---:|
|1083 droop|control|0|2324.7|21.33|.332 / 38.3|
|1095 pendant|earlier drift, less final reach|2|1673.2|0|.331 / 38.2|
|1096 crosscut|reverse terminal tilt|12|501.7|23.67|.331 / 38.3|
|1097 swing|both|0|796.3|0|.328 / 38.3|
|1098 gravity|smooth drift, hanging corner|0|2448.7|0|.329 / 38.3|

Reverse area covers the entire visible short tail before ink. Winding counts
are identical at torso scales .85, 1 and 1.15. Exclude pendant and crosscut
from preference tests. The separate ribbon proof passes even for those two.
A continuous sheet can turn back at the notch. All depth values and the
knot row are fixed. Crosscut and swing also shift the lip-to-knot interval
by up to 0.378 at normal scale through the shared Hermite tangent.
Gravity and pendant keep every tied row. All five pass the collar,
proportion and depth checks. The long reverse area remains 2437.6.

The new paths recover the placket at the cost of more sleeve outline.
In the same window the falling tail hides 21.44 of sleeve silhouette in
droop, 71.15 in swing and 45.83 in gravity. Cuff outline losses are 11.79,
28.33 and 33.34 respectively. The changes move the overlap to another joint.

## Independent reading

Four fresh bundle reviews found stiff posture, simplified face, hair and
clothing. Detail 1 is train and cream fold at (0,736), detail 3 is teal
train under pink light at (288,896). Neither contains the reported
shoulder or bow. Detail 2 shows bow and far arm at (544,544) only for
crosscut. Its narrow diagonal was flagged. The others show hair over
the near arm at (896,672). Both panes checked against source images.

Two enlarged comparisons in opposite order (1098/1083/1097 and reverse)
prefer swing. Both see overly regular loops. One read a pink descending
end. Whole comparisons (1083/1097/1098 and reverse) weakly pick swing
and droop respectively. Pose, face and folds dominate at frame scale.

A teacher-only reader followed pink down to about (660,594) and could
not confidently join the colours. A separate reader given (570,640)
saw blue ribbon continuing under the pink, with the join uncertain.
Four-connected RGB sampling checks the colour extent only. The old
(582,640) probe hits green in swing. Use (570,640), inside blue for all
three, with summed RGB tolerances 30/50/70. The teacher spans y600–682
at the widest tolerance, droop 615–672, swing 625–667 and gravity 604–679.
Gravity still lies to the right near the turn (x606–622 against 580–600
at y610, tolerance 50). A matching vertical extent cannot certify a join.

Keep swing as the local preference and gravity for a continuous blue
reverse with an unchanged tie. Neither replaces the whole control.

The local opening does not clear the entire placket. Across the full
strip the tie itself still hides 14.52 units in each viable draft. Drop
hides another 70.76 in droop, 45.47 in swing and 46.53 in gravity.
The corresponding outline losses on sleeve silhouette 1 due to drop
are 53.70, 103.41 and 78.09. These sums describe projected lengths,
not a preference for a larger or smaller gap.

## Replay

Use Bash from the repository root. The two rejected controls fail the
historical terminal winding assertion as expected. The independent rail
check prints the counts at every scale. Check the log for any other failure.

```bash
set -eu
mkdir -p .tmp
out=$(mktemp -d "$PWD/.tmp/tails.XXXXXX")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-25-tails
py=$PWD/.venv/bin/python
for v in droop pendant crosscut swing gravity; do
  bash docs/evidence/2026-12-25-ear/render.sh "$out" "$v"
  (
    export PYTHONPATH="$out/$v/$p:$out/$v"
    flag=()
    if [[ $v == droop ]]; then flag=(save); fi
    "$py" -B "$d/rails.py" "$out/control" "${flag[@]}"
    for script in 2026-12-16-ribbon/proof 2026-12-24-bowpath/throat \
      2026-12-24-roll/sections 2026-12-24-proportions/audit; do
      "$py" -B "docs/evidence/$script.py"
    done
    if ! "$py" -B docs/evidence/2026-12-24-tips/cut.py; then
      [[ $v == pendant || $v == crosscut ]]
    fi
    "$py" -B "$d/behind.py" .25
  )
done
bash "$d/pairs.sh" "$out" "$out/read"
"$py" -B "$d/turn.py" image.jpg "$out"/{droop,swing,gravity}/check1/draft-fullres.png
```

## Whole rubric, swing

Bundle p1097 from the replay. Target SHA-256 begins 322ad77c0cfd28fa,
native draft 4256d9bf89de5627. Both independent readers measured
(127,204,191) with x717 at both tolerances, saw sitting at right and
located the dark lap at bottom left or centre. A also located the pink
zigzag on it. B described the pink and cream form as a background star,
so do not infer layer order from that description.

| Reader | Identity | Figure | Silhouette | Features | Occlusion | Composition |
|---|---:|---:|---:|---:|---:|---:|
|rub1103a|4|4|4|3|4|3|
|rub1103b|4|4|4|4|4|3|
|Mean|4|4|4|3.5|4|3|

A took the expression deduction from five. B initially gave three,
then on rereading the exact condition kept four for the pose and
withdrew the deduction because the face looked alert, not blank.
Both name the loss of the shy downcast look as the largest defect.
A found the nose scratch-like. B could not clearly follow both arms.
Both questioned the hand and chest panel crossing at the skirt and the
simplified middle distance. No contested axis. The agreement on numbers
does not resolve the different interpretations of expression or layer order.
The optional similarity alarm is unavailable because open_clip and torch
are absent in the project environment. No pass or promotion.
