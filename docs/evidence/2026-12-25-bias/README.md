# Can two interior folds carry the seated turn?

[The raised facing](../2026-12-25-rail/README.md) separated from the
forearm but the torso still read upright. The [earlier shoulder study](../2026-12-24-axis/README.md)
found that the navy facing already slants more than the teacher in
one chest section. Before moving the body again, hold the body, belt,
hand, hem attachment, lights and pen roles fixed. Ask whether cloth
falling from the opening and a fold pointing toward the raised knee
help individually or together. A strong explanation predicts a
consistent preference at whole scale.

## The two changes survive compilation independently

Spill lets the near blouse front use the full sag available at the belt.
The far side still takes up half. Drag, an earlier trial carrying the
outer corner farther down, reversed a triangle at 31° and was rejected
before rendering. Spill keeps the sewn edge on the shirt, in front of
the belt at overlap and clear of other cloth at the six tested turns.
The largest displacement across the three sampled knot changes is
under 0.003 for a 0.002° turn.

Bias runs the long tuck to row 46 instead of 36 and carries its centre
five material columns toward the knee before releasing it into the hem.
The visible edge changes direction at (615.9,782.0), then comes back
right. Length alone overstates the directional cue.

| draft | lowest near shirt y | visible fold end | arc length | edge F1 / distance |
|---|---:|---|---:|---|
| 1053 crest | 699.6 | 643.3,776.1 | 65.8 | .325 / 39.3 |
| 1056 spill | 707.4 | 643.3,776.1 | 65.8 | .324 / 39.3 |
| 1057 bias | 699.6 | 620.8,810.3 | 118.1 | .325 / 39.3 |
| 1058 confluence | 707.4 | 620.8,810.3 | 118.1 | .324 / 39.3 |

The near rim and three supporting fills change independently of the
long fold edge and two apron fills. Absolute channel differences at
native size reproduce each intervention with the other present. Their
vertical bounds are disjoint, [684,708) and [729,811).

In opposite orders (1057,1053,1058,1056 and reverse), one enlarged
reader tied all four. One slightly preferred bias but missed the same
fold in confluence. Both whole readers tied the four for pose.

## Does the pleat need more cloth at its root?

Sample the cool blue wedge separately from its thin edge. In the teacher
two red cutoffs agree on these runs. At y740 ignore a separate island
touching the left edge of the sampling window. Draft values are visible
SVG widths before ink, so compare the taper only.

| y | teacher pixels inclusive | crest | bias | 1061 wedge |
|---|---|---:|---:|---:|
|740|644–681|13.9|17.2|43.4|
|750|636–666|12.4|17.4|34.9|
|760|629–650|9.1|15.3|18.9|
|770|621–631|4.5|11.0|0|
|780|none|0|5.5|0|

Wedge retains the original stop, brings the centre to the adjacent
material guide and triples the opening half-width. It releases the
two local guide columns but preserves both actual pull lines. The
bank ends at (611.2,769.1), already left of the teacher's last run.
Its train path serializes differently. Train spans agree at unit and
quarter-unit spacing. From row 780 down the largest native change is
one level of blue. Wedge alarms .324 / 39.3.

With bias, wedge and crest shown in that order and reversed, enlarged
reads split between crest and bias. Both picked the last pane and
misidentified the long or wide fold. Whole reads gave a tie and a weak
crest preference. Four individual report reads still saw broad smooth
clothing, stiff posture or blunt locks. The 128-unit windows at
(896,544), (0,736), (288,896) contain hair with cuff and arm, cream
fold with train, and train under lights. They cannot locate the
reported collar and bow errors. No reliable pose gain. Retain crest
as the construction control and shortloop as whole control.

## Where a dark band could actually sit

The [pen study](../2026-12-24-edging/README.md) varied a stroke along
the free edge of the facing. The current stroke is 3.5 units wide.
Two green cutoffs on the teacher reveal distinct navy runs within
columns, separated by other colours. Vertical lengths are not normal
widths. The intervals alone do not identify a material.

| x | teacher dark blue runs | crest facing extent | crest train begins below loop |
|---|---|---|---:|
|540|870–891 and 931–951 at stricter cutoff|809.8–914.4|914.4|
|580|899–920 and 939–951 at stricter cutoff|862.0–915.6|915.6|
|620|928–948|891.6–919.7|919.7|
|660|940–955|913.3–929.5|929.5|
|740|775–791 and 901–924|766.6–878.2 and 892.3–926.0|926.0|

At 540 the upper interval falls entirely on the facing, the lower
entirely on the train in the current projection. At 620 and 660 the
facing ends before the only dark run begins. Recolouring the facing
alone cannot carry the lower arc. Test a turned dark border with its
own material width against a separate border on the supporting train.
Check whether both banks turn together when the knee moves. Preserve
the pale return between them. No whole gate or baseline change.

## Reproduce

Four fresh teacher-free builds and one reused control, each 22,695
faces. Each passed 11 tests (187, 184, 189 and 172 seconds in numeric order). Two native checks per new build agree byte for byte. The cloth
test checks all 3,808 triangles between the pull columns against the
scene for transverse intersections and projected reversals, including
the portion left of the belt centre. Nine hip and fifteen knee samples
share the neutral pose. These sweeps cannot certify arbitrary motion.

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/bias.XXXXXX")
o=docs/evidence/2026-12-25-bias
i=docs/evidence/2026-12-25-azure
for v in crest spill bias confluence wedge; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
done
bash "$o/probe.sh" "$r"
for group in bias wedge; do
  bash "$i/pair.sh" "$r" "$r/$group-read" "$group"
done
.venv/bin/python -B "$o/read.py" "$r"
.venv/bin/python -B "$o/sections.py" "$r"
```
