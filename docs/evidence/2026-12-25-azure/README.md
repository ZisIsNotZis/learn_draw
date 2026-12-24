# Blue irises and a seated silhouette

## Isolate the colour

Start from the two [openings](../2026-12-25-canthus/README.md) that
preserve the rose. Give the upper iris its own blue from the earlier
two-eye study. Within each pair the entire compiled SVG is byte-identical
after substituting just two fill values (#27606b to #416cb0), one per
iris. Both changes stay inside [626,757) × [253,300) in the native PNG.
So an apparent change of gaze or lash shape within a pair cannot be
attributed to movement of the landmarks.

|Frame|Opening|Upper iris|Edge F1 / colour distance / coverage|Native PNG SHA-256 prefix|
|---|---|---|---|---|
|1029 shade|original|teal|.324 / 39.5 / .735|b413bd9409b6014d|
|1039 azure|original|blue|.324 / 39.4 / .736|d53f12042c2cae17|
|1033 reach|extended|teal|.324 / 39.4 / .735|6e31572c677a7689|
|1040 azurewide|extended|blue|.324 / 39.4 / .736|161107680981fea0|

Reuse shade and reach. All four have 23,501 faces. Each new build passed
11 tests in about 177 s with no teacher in the build tree and byte-identical
native PNGs across two checks. Metrics are breakage alarms only.

Fresh Luna reads in table order and reverse, reference left.

* At 3× both 1041 readers chose azurewide and identified the blue. Both
  still found the eyes round and too open. One thought azure was brighter
  than azurewide. The fill is identical.
* At native head scale 1042a tied all four. 1042b hesitated between reach
  and azure, calling both teal though azure is blue. Both found the face
  frontal and locks heavy.
* At whole scale 1043a put both blue versions first together. 1043b tied
  all four. Both still saw a stiff upright torso. Separate provisional
  five-image reads 1039 and 1040 also identified the pose and simplified
  clothing. All three report windows match their controls exactly. The
  second (0,736) and third (288,896), both 128 square, show cream fold
  and train, then train beneath lights. Claims of shoulder and bow errors
  in those windows are misplaced. The first (896,544) contains hair,
  sleeve, cuff and arm.

Carry azurewide for the local colour and its aperture. Keep shortloop as
whole control. Stop eye changes. There is no evidence of a resolved
expression or whole-figure pass.

## Where the forearm meets the lap

[Moving the whole chest](../2026-12-25-balance/README.md) did not resolve
the seated read. The light and dark shapes either side of a gap define a
second test. At (790,700) the teacher has RGB 77/166/179 and the control
76/166/174. Take the eight-connected field within ±8, 15 and 25 per
channel of each frame's own sample. The lowest row is 768/769/770 in the
teacher and 821/821/822 in the control. A colour field need not correspond
to a single physical surface.

|Row|Teacher interval at ±15|Control|Control before ink, cloth end / arm start|
|---|---|---|---|
|720|757–842|765–847|764.4 / 849.5|
|740|782–829|779–835|778.2 / 837.3|
|750|795–823|783–830|783.1 / 831.7|
|760|807–817|786–824|785.6 / 826.3|
|780|closed|783–814|781.4 / 816.3|

At 760 the extra 28 samples split 21 on the cloth side and seven on the
arm side. The light apron turns inward before the train takes over. At
780 the teacher has pale blue beside the arm where the control leaves
open space. Do not move the wrist or lengthen the sleeve to close this.

### Test the support before drawing

Deform the common cloth support from belt to loaded hip, holding both
ends and the far side fixed. Weight the lateral excursion by squared
distance from the waist axis normalized to the hip, capped at one.
Use the seat depth for the excursion. Compare the following with 11
chest yaws (26–36°) and eight displaced hips (±8 on each axis around
the nominal hip, chest yaw 31°). Stop invalid probes at first crossing.

|Probe|Construction|Result|
|---|---|---|
|hip|symmetric sine-squared bulge|arm crosses apron at hip offset (−8,+8)|
|flank|cubic peaking two thirds down|arm crosses apron at (−8,0)|
|rest|flank with forearm staying forward until the wrist|crosses facing at (−8,+8)|
|recede|flank with depth receding by the knee ridge relief times the same weight|clear in all 19|
|bear|recede plus the arm change|also clear, extra arm change unnecessary|

Recede retains the original arm. Across nine hip positions the facing
and apron share their seam, the wrist and fingers pass the grasp checks
and no transverse cloth crossings are found within the sampled flank.
The cubic alone and recede have the same projected grid. In nominal pose
their cloth first overlaps the forearm at row 783, then separates for
five rows near the wrist before meeting it again. The gap can reopen
for longer when the hip moves. A single connected colour sample cannot
rule out a second opening. Do not infer weight-bearing from overlap.

### Render and independent reads

1044 recede uses the same 23,501 faces as azurewide. Its 11 tests passed
in 169 s. Both checks agree
byte for byte (native SHA-256 prefix f4fd5ff12ce9662f). Edge F1 .325,
colour distance 39.5 and coverage .735. Six cloth fills and eight cloth
strokes change, with native differences in [509,816) × [709,927). No
arm or hand path changes. The three report windows are unchanged.

The connected field now ends at rows 779/779/780. At y760 it spans
811–824. The provisional report-only reader still saw a stiff upright
pose. Both whole comparisons (1046a/b, opposite orders) tied the pair.
At 2×, 1045a did not rank the drafts and 1045b mistook a whole pair for
the reference. Repeat with the shared left pane explicitly identified.
1045c tied both. 1045d slightly preferred recede but reversed the direction
of the change. The apron actually extends from x785.6 to about 811 at
row 760. Do not adopt a silhouette on that rationale. The common complaint
about missing layers has a separate mechanical test.

At x775 the teacher shows a pale blue run from y755 to 802. The first
triangle of the facing projects to y786.9 in azurewide and 789.1 in
recede. At x785 the teacher run begins at 760. The original facing
never reaches this column and the new one begins at 787.9. At x795
the teacher starts at 764–765 and recede at 787.1. These are raw
triangle extents before depth or line work. The original colour does
not establish material identity, but no change in visibility alone can
expose this facing where it has no support. Test an earlier turn of
the binding over the rounded thigh while keeping the hanging lower loop
and its attachment. Compare against recede and check the secondary
opening under hip shifts. [Raising the entire side](../2026-12-24-loop/README.md)
previously lost the lower opening. Keep the whole gate open.

## Reproduction

Use the repository root. The recorded run reused the two colour controls,
probed isolated copies before rendering recede and verified the clean
replay's figure module against the probed copy. The wrapper below also
builds the controls and rechecks the counterexamples.

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/colour.XXXXXX")
i=docs/evidence/2026-12-25-azure
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for v in shade reach azure azurewide recede; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
done
bash docs/evidence/2026-12-25-canthus/plates.sh "$r" "$r/read" azure
bash "$i/pair.sh" "$r" "$r/body"
bash "$i/structure.sh" "$r"
for v in azurewide recede; do
  .venv/bin/python -B "$i/gap.py" "$r/$v"
  PYTHONPATH="$r/$v/$p:$r/$v" .venv/bin/python -B "$i/lining.py" image.jpg
done
```
