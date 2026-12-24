# Does an upright read come from the clothing? · 24 December

Keep pinroll as a collar study, tipplane as control. Neither reverse-order
reader ranked the four viable crops by pose. Both saw a slight tilt.
One called the bow too regular, the other the blouse too pointed.
The five independent full comparisons still reported flat cloth, a
rigid arm or a front-facing upper body, broad locks and lost skirt layers.
The second detail was sometimes called a hat or collar junction.
At (0,768) it is the cream fold and train. The other windows at (960,576)
and (512,832) contain hair with cuff and arm, then apron, lining and train.

## Anchor evidence

At 31° yaw the midpoint between sleeve seats is (751,457). The shirt's
lower edge has midpoint (680,688), giving a 17.19° lean from vertical.
The projected rear pelvis (837,822) follows from the model. The teacher
does not expose this point. At row 700 the observed belt spans roughly
603–749 in the teacher and 606–754 in tipplane. The navy facing between
rows 610 and 660 drifts from 659.5 to 654 in the teacher, from 664 to
656 in the control. This local cue already slopes more in the draft.
Neither the facing nor the hidden hip measures a skeletal angle.

The collar opening and knot now project half a neck width forward
in the turned chest frame, displacing them about 14 units to the left.
In the chest window the pink right edge moves from 787 to 773 against
771 in the teacher. The knot uncovers the placket from y586 instead of
604, while its lower end remains at 682. The teacher's navy facing
first appears in the sampled rows at 610. This earlier exposure is
a tradeoff. The collar is set when the layout is constructed. Sweeping
chest turns afterwards tests clearance with that collar fixed.

## Why keep the failed sleeve?

At row 520 the far cream run starts at 585 in the teacher, 611 in
tipplane. Sharing extra cloth between radius and outward centre drift
appeared to correct this. But the two envelopes peak at different
stations. Five triangle pairs cross the shirt at 36°. Putting the
allowance only on the free edge preserves the inner pattern and clears
all eleven sampled turns. This revision starts at 590 on row 520, yet
already reaches 598 on row 480 against 615 in the teacher. The puff
comes too early. Keep it as a counterexample to simply widening the
figure. No change to body lean follows from these trials.

|Replay|Treatment|PNG SHA-256 prefix|F1|Colour distance|
|---|---|---|---|---|
|tipplane|Control|106167bbe550|.318|41|
|farpuff|Radius and drift|8f46f84c9eac|.319|40.9|
|pinroll|Projected pin|f88bc6cace4d|.322|40.5|
|puffroll|Both|23d6583b78ee|.324|40.5|
|outerpuff|Free edge only|cfd07b06eeb4|.319|40.9|
|outerroll|Free edge and projected pin|e973c54fb647|.324|40.5|

Run `bash docs/evidence/2026-12-24-axis/review.sh` from the project root.
The last two columns are alarms only. Use stripe.py and the proportions
study's bands.py on image.jpg outside the build for teacher observations.
frame.py compares geometry fingerprints at every integer turn from 26°
to 36° across the six builds. The shirt, belt, near sleeve, arm, hand,
far cuff and arm, face and apron stay fixed between treatments.
Both sleeve joins and both collar pin contacts hold. The intersection
probe covers transverse shirt crossings, not arbitrary tangencies.
verify.py checks native comparison pixels and reports visible sleeve
edges from the SVG. Each new variant received two matching PNG checks.
All five new builds passed 11 tests apiece. A second isolated replay
matched figure.py, families.py and sleeve.py in all six directories.

## Whole review of pinroll

The full-size PNG was f88bc6cace4d016bc838b9ee70f3b5aff42566562747b882ec072c396df294ed
(p905). The first pair reported the rightmost mint pixel at (1023,462)
and approximately (735,640). Both recognized the seated figure and pink
fold. Neither located the thin extension at (717,383–385) confirmed
again by ../2026-12-24-sleevewind/sight.py. Discard both vectors.
Both independently flagged the organisation of light over the lower
garment. The teacher has a pale blue crest beside the warm one above
the lap. The current rose band has one head, with the mint return
on the other side of the figure. Check that fork and the alternating
banks against the garment underneath before editing the skirt again.

### Sample audit

A second pair measured independently. The interior pixel at (100,500)
has RGB (142,209,188). The largest eight-connected component stops at
x567 or x590 at channel tolerances 20 or 25. That reader also described
a decoration from the draft instead of the original. Void. The other
sample at (100,420) gives (127,204,191) and reaches x717 at y383–385
at both tolerances. sample.py reproduces all four results. Use the
latter sample consistently. The expected colour and endpoint stay
with the manager. Neither is supplied to readers.

Reader r911b measured the latter point, saw the seated figure at right
and located the coral zigzag at x220–550, y625–1024. A3 B5 C4 D4 E4 F2.
The gaze appeared level, the hands and features identifiable, the
lower overlap unclear. Primary request was to clarify how skirt, dark
lap and hand overlap in the middle distance.

Fresh replacement r912a measured (127,204,191) and x717 twice, saw
sitting at right, and located the pink angular decoration at x205–520,
y625–1024, calling it bow-like. This identifies the same coloured
shape without establishing its meaning. A4 B4 C3 D4 E4 F3. The second
arm was less clear, the figure too frontal. Main request was a more
coherent turn from torso through arm to skirt.

The two sighted reads give **A3.5 B4.5 C3.5 D4 E4 F2.5**. No difference
reaches two. Identity, silhouette and composition fall below four.
Neither reader clearly saw the hand and front panels crossing the skirt
edge. Both reported simplified mid-frame shapes and gradients. The
teacher itself varies across the mint wave, so compare fields individually
before inferring a need to flatten any of them. No whole pass or promotion.
