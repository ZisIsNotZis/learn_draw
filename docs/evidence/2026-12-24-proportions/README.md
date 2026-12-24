# Does the figure need rescaling? · 24 December

Keep dressed as a shoulder study and droppedcollar for the narrower
windblown lock. Retain [turnseat](../2026-12-24-kneeroot/README.md) as the
pose control. No global scaling or translation is justified by these
landmarks. No reader preference or figure pass is claimed.

## Register the extremes before moving the character

Use the original and the exported 1024-square check. bands.py reports
colour runs inside fixed observation windows. These are sample bounds,
not feature segmentations. landmarks.py instead follows the visible
named SVG fills before strokes and light. Its bounds can extend beyond
the frame. Coordinates below are in frame units from top left.

|Observation|Original|turnseat|dressed|
|---|---|---|---|
|Dark hat binding, left and top extremes|428,20|428,17|428,17|
|Green eye centres, left then right, rounded|630,277 and 725,275|632,280 and 725,277|unchanged|
|Lowest warm chin sample|377|378|378|
|Waist at y=700|603–749|606–754|606–754|
|Wrist light run at y=830|790–827|796–825|796–825|
|First pink tie row inside chest|456|425|452|
|Blue over near shoulder at y=440|852–906|822–846 then 890–936|continuous across 832–938 in fills|

The reference cheek at y=345 runs roughly 642–742 between locks,
against 636–747 for the old face fill. Both eyes are in place, but the
green is taller in the study. Neither the placement nor the colours
prove expression. At y=480 the original has pale sleeve almost to 857,
then blue banks 860–875 and 884–911. The old study instead exposes a
second strip of sleeve from 861 to 915 between the thin lock and rear
fall. The error concerns which surface reaches the shoulder. The hat,
eye spacing, chin, belt and wrist do not move together as a displaced
or enlarged figure would.

## Two factors and their limits

1. **droppedcollar** lets the shoulders recede a quarter of the neck
   width instead of half. The collar hangs half a neck width lower at
   the points and half that drop at the shoulder folds. Both leaves
   meet the same physical tie pin. The shoulder midpoint goes from
   (765,457) to (751,457), the pin from (710,476) to (703,503).
   Shirt axis from belt to shoulders goes from 20.2° to 17.2° right
   of vertical. The temple follows the moving shoulder, so the last
   fringe boundary changes too. This is a coupled drape and posture
   test. It cannot attribute a preference to either change alone.
2. **windbank** turns the leading tangent outward and spreads the
   outer bank before the hair goes edge-on at the cuff. It is still
   rooted on the shared fall edge. The cubic handle compensation also
   changes the trailing arc below the cuff. Only this lock changes
   geometry for both comparisons with and without the collar edit.
3. **dressed** combines them. At y=480 the blue now starts at 851.
   The pale interval between the two locks in the original is missing.
   At 520 the study exposes 903–910, whereas the original exposes
   881–896. The two banks still do not separate correctly. Do not
   keep widening the same lock.

At 31° the sleeve area covered by the front lock is 2282, 2525, 6144
and 5525 square units for control, droppedcollar, windbank and dressed.
These are differences after removing one surface. Across chest angles
26–36° the lock still crosses the cuff, clears the arm and hand and
retains a single outer arm line. The narrowest clearance at 36° in
windbank is about 2.7 units. Both sleeve seats, both collar contacts
and the wrist share their anchors. The upper-body audit compares
nondegenerate triangle pairs of different owners spanning y=280–750
for transverse crossings. Separate checks cover coplanar overlap of
the lock, its root, the chest seat and nine hip positions. These
checks do not assess perceived depth or anatomical accuracy.

## Independent observations

Three fresh five-image reads still report a stiff upper body or smooth
skirt, blunt hair masses and unresolved eye and bow detail. All have a
train-only opaque surface at (416,896) before the light and three skirt
surfaces at (608,896). The remaining enlarged window in droppedcollar is
(800,416), sleeve with hair and bodice. In the two wide-lock studies
it moves to (896,544), including cuff, hair and arm.

Two readers saw paired 1:1 plates (425,180,599,535) in control, dressed,
droppedcollar, windbank order and its reverse. Neither could rank the
four. One still found the bow high. The other saw upright shoulders
and mistook chest layers for a hand. A separate dressed-only pose read
allowed sitting or suspension and could not assign weight to the hand.
Do not infer a better whole pose from a closer garment landmark.

## Replay

Run `bash docs/evidence/2026-12-24-proportions/review.sh` from the
worktree root. Builds are isolated from the teacher. All three new
suites passed 11 tests (207–218 seconds). Two checks per study agree
byte for byte. compare.py checks the plates and fixed geometry.
Breakage alarms carry no preference.

|Study|Edge F1|Colour|PNG SHA256|
|---|---:|---:|---|
|turnseat|0.281|44.5|3045e2dac8890fe3a2b6e7f51b2910b055af99c7e04fc99ee0705efd6accd4c2|
|droppedcollar|0.299|44.1|35adf3a67c03ea5dc9a6b2fa2dc49b8e5afb0219bbc14d91dfd94a2c49a0ba3b|
|windbank|0.282|43.8|4828a91317c409cbeaf5b18fd9e380ddccabff3ba751f69c8312a88599f57f52|
|dressed|0.301|43.5|585ff672d0a7986b0e780c290337e25b143f91971779e5c9f3a46256bbc2ffec|
