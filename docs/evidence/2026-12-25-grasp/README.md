# What tells us the hand meets the skirt? · 25 December

Two [native readers](../2026-12-25-inlet/README.md) could not see
the hand or chest panels crossing the skirt boundary. One saw a
possible extra limb. Is the hand breaking into separate points, or
does the arc of light below the fingers suggest a continuation?

## Finger grouping crossed with the rose return

Keep seaglass's wrist, palm and finger lengths. Give the middle and
ring finger only a tenth of a knuckle width of differential spread
instead of four tenths. Preserve separation at the index and little
finger. Remove the entire rose return independently, keeping the
mint light and the rest of the lap. This removes a feature present
in the teacher, so use that condition only for diagnosis.

|Study|Spread|Arc|Edge F1|Distance|
|---|---|---|---|---|
|1137 seaglass|even|yes|.325|35.5|
|1142 pair|grouped|yes|.325|35.5|
|1143 noarc|even|no|.323|35.6|
|1144 pairplain|grouped|no|.323|35.6|

The grouping changes only the last two finger fills and five strokes.
After ink, positive horizontal space between the middle and ring
finger falls from 14.25 units of common height to zero (quarter-unit
sampling). Their fills remain separate. Changes are confined to
[843,871) × [874,903). The arc affects [814,907) × [916,1024).
Its removal leaves every other SVG byte intact. Neither factor alters
the wrist. Independent hip displacements of ±8 in both directions
keep all nine wrist, digit, ink continuity and crossing checks clear
in both hands. The palm covers 183–564 square units of cloth, and
the train conceals 134–142 of the index. The ring finger shows 78%
with grouping and 80–81% without, relative to removing the skirt.

The first pair render and two more checks (3 and 4) have SHA-256
prefix 8afbd3623123. Check 2 alone has a solid white 7 × 7 square
at the bottom right instead of RGB 76 166 174. The script stopped
at the PNG comparison. The same SVG was checked again twice and its
bundle verified. Review used check 1, identical to check 3 in all
five panels. The intermittent screenshot discrepancy remains unexplained.

Three independent single reads saw simplified folds and locks,
an altered pose and a dark crossing through the pink. The verified
windows start at (0,736) on cream and teal skirt, (864,480) on
hair and cuff, and (288,896) on skirt under rose light. The first
does not show a shoulder and the third does not show the bow.

At 2×, 44/37/43/42 and reverse, one chose 43 for less clutter, one
tied 43 with 37 for contact. A claimed change at the wrist is outside
both differences. Both still saw a poor join. Whole 43/42/44/37 and
reverse tied for pose and composition. Keep separate fingers and the
arc. Neither explains the full-frame reading.

## Let the cloth move

Keep the open hand and all lights. Test the hypothesis that the skirt
edge should respond to the curl. Measure distances in half knuckle
spans, R. Give the outer edge an outward pull over four R of drop and
fade quadratically over three warp intervals. This is a kinematic
drape hypothesis. The hand is posed on the unloaded support, and
the cloth responds before its lines and visibility are calculated.
It is not a simulation of forces.

Starting at the index root caused a transverse intersection with
that digit in both trials. Start under the first bend instead. With
drop d in units of R, the short turn uses d((4−d)/3)³ and peaks at
one R. A .85 R pull still crossed the index at hip offset (+8,+8).
Reject it. Keep the .45 R short turn. Try the wider reach with
(d(4−d)/4)² instead. This one starts and ends tangent and peaks
farther down, at two R. Width and timing vary together.

|Study|Maximum outward displacement|Index hidden at rest|Finger visibility at rest, index to little|
|---|---|---|---|
|1137 seaglass|0|137.96|41%, 57%, 80%, 100%|
|1147 drawcloth|6.76|156.84|33%, 45%, 69%, 100%|
|1148 broadturn|13.36|147.01|38%, 48%, 67%, 98%|

Displacement uses frame units. Hidden area is the gain in visible
square units when cloth is omitted. Visibility fractions compare
against the hand without cloth. The smaller pull hides more index
because it rises sooner. At rest the exposed palm still covers 376.56
square units of train in each. In all nine hip positions both preserve
the hand grid exactly, retain triangle orientation in the moved
cells and pass the seam and transverse limb tests. Only 12–15 train
vertices move. These checks establish depth order, not pressure.

Both new frames measured F1 .323 and distance 35.6. Each repeated
the same full PNG in both checks. The changed area starts at y872
for both. The affected paths are the train, its selvedge and grip
crease, and clipped finger fills and lines. The single readers again
saw simplified folds, locks and a dark edge through pink. The three
automatic windows are the same as in the finger comparison.

At 2× (48/37/47 and reverse) each chose the last sample. Both
questioned the join. Their opposing descriptions of a dark block
at the wrist cannot be explained by a change to the wrist at
y834–837. Both whole comparisons (37/47/48 and reverse) tied,
again describing a more upright pose and less diagonal lap.
Keep the short turn as an example of early overlap and retain
seaglass as the undisturbed hand. The two different timings demonstrate
that the largest displacement is a poor guide to which finger disappears.
No evidence of a whole improvement. Stop changing the fingertips.

## Replay

All five new frames passed 11 tests each (173–183 seconds per suite).

Run from the worktree with Bash. The checks use separate directories.
If a repeated screenshot differs, preserve both and compare the actual
extent before using the bundle. Never repair the image.

```sh
r=$(mktemp -d)
d=docs/evidence/2026-12-25-grasp
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in seaglass pair noarc pairplain drawcloth broadturn; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v" || exit 1
done
bash "$d/support.sh" "$r"
PYTHONPATH="$r/seaglass/$p:$r/seaglass" "$py" -B "$d/cloth.py" "$r"
bash "$d/pairs.sh" "$r" "$r/plates"
"$py" -B "$d/verify.py" "$r" "$r/plates"
"$py" -B docs/evidence/2026-12-16-grasp/gaps.py "$r"/{seaglass,pair}/"$p/artwork.svg"
```

## Where the eye follows the body

Ask four fresh readers separately which line gives the body its
direction. Both teacher readers traced a descending left edge from
the shoulder toward the waist. Both seaglass readers followed the
long sweep from the left curl and called it a cape. The latter is
a perceptual label, not a scene part. Two per image do not establish
causality. One teacher reader placed the lower turn near (545,740).

At x520–649, RGB tolerances 15 and 22, the blue run at y650 spans
548–587 or 547–588 in the teacher, only 554–572 in seaglass.
At y680 the teacher has teal at x551–575, at y710 around 546–574
with a small interruption and at y740 around 543–570. No such run
longer than four pixels survives at those heights in the study.
Before light and ink at y680.5 the field leads directly to far arm
at 585. At y710.5 it meets the cream fold at 571, and by y740.5
that fold already starts at 541. The blue at y650 belongs to the
bow ribbon. Treat the lost teal continuation and the width of the
crossing ribbon as separate hypotheses. The reader's ‘bodice edge’
spans multiple parts. Moving the torso alone would not move them
as a unit. Compare the far side with the [earlier sash](../2026-12-24-sash/README.md)
before committing to a material interpretation.

Run `"$py" -B "$d/shoulder.py" "$r/seaglass/$p/artwork.svg" "$r/seaglass/check1/draft-fullres.png"`
in the replay shell.
