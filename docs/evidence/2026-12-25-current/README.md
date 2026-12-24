# Light across the swell and the return by the knee · 25 December

Does the impression of a misplaced background come from the direction
of the wash? Hold every path still. Take warmth down and left along
the normal to the line from the wind tip to the trough. Preserve ramp
length and the value at the midpoint of the curl span and vertical
drop to the far knee. Cross this with a second ramp, replacing both the
old stops and their spacing with a direct blend from the cool right
to warm left. This tests a ramp as a unit, not the endpoints separately.

## Same height, different light

Median RGB in three 9 × 9 interiors at y=630. The last two columns
are whole-image breakage alarms. Even edge F1 changes with identical paths.

|Draft|x=100|275|540|F1|Distance|
|---|---|---|---|---|---|
|Teacher|170 214 179|150 209 183|124 202 187| | |
|fore · vertical|142 209 187|142 209 187|142 209 187|.330|38.3|
|drift · tilted|159 214 184|142 209 187|128 205 189|.325|36.9|
|lagoon · vertical, new ramp|146 209 184|146 209 184|146 209 184|.329|38.2|
|ebb · tilted, new ramp|157 211 181|146 209 184|128 205 189|.324|36.6|

Both tilted versions recover the direction. At y=510 the original
ramp still compresses the transition (red 132 to 121 versus 144 to
111 in the teacher). Ebb gives 137 to 111. Neither creates the
distinct green at (100,710). Ebb is still 171 214 177 there.

All three fresh single-draft readers describe a stiff upright pose
and simplified overlaps. In the checked windows, the lost curve at
(0,736) belongs to the cream fold and skirt, despite one head-area
attribution. The right window (864,480) includes hair and sleeve.
At (288,896) the pink crossing is light over teal skirt. Calling it
a ribbon expresses how solid it reads, not evidence of a ribbon mesh.

## A second boundary

At the left margin an almost uniform green runs down toward the blue
bank. At x=20, 60, 100 and 140 the runs near RGB 128 197 160 span
y=598–741, 668–735, 701–731 and 724–729. The taper and abrupt
change suggest a separate plane. Colour alone cannot establish depth.
Use fore again to avoid confounding this test with the wash. Roll a
single return from the lip through the bend above the foot of the pale
eddy toward the far knee. Keep it behind the near current in both tests.

|Draft|Order relative to eddy|Changed extent, half-open|F1|Distance|
|---|---|---|---|---|
|underpool|behind|37,633 to 106,717|.330|38.3|
|overpool|in front|0,565 to 126,732|.329|37.4|

The behind version leaves only an interior sliver. The front version
reaches the margin, with runs 594–728, 664–727, 713–727 and none at
the same four stations. At x=120 the teacher still has 17 rows.
Keep this ordering locally. The tip closes early against the blue bank.
The two single reads still find the missing curve, hair and pink
crossing. Their second window moved to (896,672), hair over arm.
The first window starts below the entire changed extent.

## Independent comparisons

IDs 1127, 1129–33 follow table order, excluding the teacher. Each
comparison used a fresh reader, with the teacher on the left.
The native window was (0,300) with width 640 and height 460.

* Window 31/27/30/29 and reverse both grouped by direction. One tie,
  one slight colour preference for the tilted pair. Both call out
  the lower junction. Whole 30/29/31/27 and reverse split between
  the vertical pair and ebb. Claims of altered bow internals or a
  moved sweep contradict the identical paths.
* Window 32/33/27 and reverse gave one tie and one preference for
  overpool's added depth. Whole 33/27/32 and reverse both tied.
  The body still reads upright to both.

Retain ebb and overpool separately for light and depth. No evidence
that combining them would resolve the posture. Preserve shortloop as
whole control. Next separate the direction of the supporting arm from
the torso by reading the negative space between sleeve, wrist and lap
in the teacher and control. Previous chest translation and removal of
lights failed to establish a convincing seat.

## Replay from the repository root

Use a fresh output directory. Each new study passed the isolated build,
two identical PNG renders, bundle checks and 11 tests. The SVG comparison
removes only the swell gradient and, where present, the new return. It
also checks the two return paths are byte-identical in opposite orders.

```sh
s=docs/evidence/2026-12-25-current
root=$(mktemp -d)
for v in fore drift lagoon ebb underpool overpool; do
    bash docs/evidence/2026-12-25-ear/render.sh "$root/render" "$v" || exit 1
done
bash "$s/pairs.sh" "$root/render" "$root/plates"
.venv/bin/python "$s/verify.py" "$root/render" "$root/plates"
.venv/bin/python docs/evidence/2026-12-25-rim/swell.py image.jpg "$root"/render/{fore,drift,lagoon,ebb}/check1/draft-fullres.png
.venv/bin/python "$s/turn.py" image.jpg "$root"/render/{underpool,overpool}/check1/draft-fullres.png
```

## Is the hand meant to brace?

Two fresh readers saw only the teacher or only fore. Both saw a
turquoise opening and a hand probably resting on the skirt. Neither
saw clear load-bearing contact. They disagreed on forearm direction.
Run `.venv/bin/python docs/evidence/2026-12-25-current/gap.py image.jpg "$root/render/fore/check1/draft-fullres.png"`
inside the replay shell. At y=650 the first cool interval spans
765–847 in the teacher and 771–880 in fore. At y=710 these are
751–853 and 759–854. The former pair samples blue versus mint in
the middle. Cool intervals can include hair, sleeve trim and cloth.
Check actual surface ownership near the elbow before attributing the
width difference to anatomy or treating a resting hand as a support.
