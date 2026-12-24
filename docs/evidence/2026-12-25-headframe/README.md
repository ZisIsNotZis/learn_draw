# Reading the head in context · 25 December

## What changes when more of the picture is visible?

The [right-hand windows](../2026-12-25-lapedge/README.md) suggested
a frontal face even after the long left arc was excluded. Keep the
same native face bytes, reveal the upper and lower context separately,
then together. One independent reader per cell described turn, pitch
and gaze. Left means screen left.

| Window | Teacher | Winglap |
|---|---|---|
| Face | 1166 mild left, level to down | 1167 mild left, level to down |
| Upper context | 1169 slight left, near level | 1168 slight left, near level |
| Lower context | 1170 mild left, slight dip | 1171 slight left, near level |
| Both | 1173 left, slight dip uncertain, gaze left | 1172 nearly frontal, slight left, gaze forward-left |

Wider windows also admit lateral context. With different readers this
cannot establish a hat or shoulder effect. Two draft readers struggled
to find the nose. The hair attribution fails a depth check. The nose
is exposed near x660, y315–321, though pale compared with the teacher.
[Rest](../2026-12-24-rest/README.md) already explored darker ink on
another slope. Leave ink and gaze alone to isolate head construction.

## Can a stronger turn survive the wide view?

Turn the sagittal plane four degrees farther left to increase the
lateral separation between nose and chin. Independently increase the
nod by three degrees to lower the eyes and shorten the lower face.
Both use the existing ear pivot and roll. Fixed costume and authored
hair anchors limit the interpretation to this range of poses.

| Plate | Turn / nod | Nose slope midpoint | Chin | Edge F1 | Colour distance |
|---|---|---|---|---|---|
| 1159 winglap | 32° / 9° | 659.7,319.1 | 689.9,379.0 | .324 | 35.4 |
| 1174 azimuth | 36° / 9° | 655.5,319.3 | 688.8,379.0 | .321 | 35.4 |
| 1175 incline | 32° / 12° | 661.1,322.8 | 692.9,379.8 | .326 | 35.4 |
| 1176 oblique | 36° / 12° | 657.0,323.0 | 692.0,379.8 | .327 | 35.4 |

Last two columns are breakage alarms. The predicted changes occur.
The corners remain joined and the lids and brows stay inside the face.
At 32° the two irises have 22 and 8 vertices outside their eye
outlines. At 36° the counts are 23 and 0. In a separate depth probe,
lift each eye white above its iris and measure any visible iris
remaining outside the white. All eight residual areas are below
0.000001 square pixels. No manual trim is needed.

## Blind reads

All three five-image checks criticised the hair masses and clothing.
1174 still looked frontal. 1175 looked large and low. The first
flag at (0,768) covers skirt and facing, so discard the shoulder
location. The second at (896,512) spans sleeve and hair. Readers
disagreed about exposed cloth. The third at (320,960) lies over
teal skirt. The third paired PNG is byte-identical in all four bundles.

Two readers compared the paired head crops in opposite orders.
One tied incline with azimuth, the other tied all. At whole scale
one preferred oblique for gaze and angle, the other tied all.
Differences extend to y810 as attached hair overlaps clothing.
These are coupled head studies. No evidence warrants changing
winglap or promoting any draft. Before changing scale, distinguish
the exposed skin window from the outer hair mass and follow the
same locks to the sleeve. Earlier fork tests already varied the tips.

## Is the face uniformly too large?

Use the longest uninterrupted warm light run as a proxy for exposed
skin. At y305, 325 and 345 the teacher spans 130, 104 and 101 samples.
Winglap spans 128, 114 and 110. The new poses span 126–129, 113–115
and 109–111. Colour can include other surfaces or omit shadows. At
y285 the eye interrupts the run and at y365 the draft is fragmented,
so neither row measures width reliably.

The near boundary has different owners. At y325 the front face ends
at x742, a lock covers x743–752, then skin returns. At y345 the face
itself ends at x752 before the lock starts at x756. At y520 the
underlock ends at x902 with seven sleeve samples before the next
surface. Distinguish a tapered cheek from a lock drawn across the
cheek. Shrinking the entire head would also narrow the already
comparable upper span. Test the jaw and side lock separately.

## Reproduce from repository root

```sh
set -e
r=$(mktemp -d)
h=docs/evidence/2026-12-25-headframe
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
for v in winglap azimuth incline oblique; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
    for probe in support spill; do
        PYTHONPATH="$r/$v/$p:$r/$v" "$py" -B "$h/$probe.py"
    done
done
"$py" "$h/width.py" "$r"
PYTHONPATH="$r/winglap/$p:$r/winglap" "$py" -B "$h/edge.py"
"$py" "$h/windows.py" "$r/winglap/check1/draft-fullres.png" "$r/windows"
bash "$h/pairs.sh" "$r" "$r/plates"
"$py" "$h/verify.py" "$r" "$r/plates"
```
