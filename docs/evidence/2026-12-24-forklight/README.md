# The fork over the lap · 24 December

Keep bluecrest for the local crossing, with pinroll as control.
The reference has a pale blue point to the right of a peach one.
The old cool return is across the figure by the wrist. The new facet
grows from the warm band's head and screens over it. Its overlap with
rose spans 26 sampled rows on the old path and 23 on the broad turns.
The fields are transmitted light in the picture plane. Their apparent
order cannot establish a physical stacking order.

|Replay|Treatment|PNG SHA-256 prefix|F1|Colour distance|
|---|---|---|---|---|
|pinroll|Control|f88bc6cace4d|.322|40.5|
|bluecrest|Cool point|bf178fdef169|.323|40.2|
|rosebank|Broader warm turns|a2eef5f7f2a4|.322|41.0|
|crestbank|Both|ad6c9f79482d|.322|40.6|

The warm alternative changes the sweep, width and fold count together.
It tests a different silhouette, so no inference about count alone.
At y985 the teacher remains warm through x540. Bluecrest is warm
at 520 but dark at 540. The broad turns already expose dark train
at 480. That early exit explains the new (448,960) crop. Its entire
enlarged window belongs to the train, despite one reader suggesting
a boot. The other windows at (960,576), (0,768) and for bluecrest
(512,832) contain hair with cuff and arm, cream fold over train,
and the front skirt, lining and train.

## What readers could distinguish

Three fresh whole reviews still saw a rigid arm or pose, bulky hair,
simple eyes and weak skirt structure. Two independent four-way readers
saw the warm band in front but each missed one of the two blue facets.
One preferred bluecrest, the other tied pinroll and rosebank. Their
absence claims fail the isolated SVG and pixel checks. In a separate
two-way comparison of the upper crossing at double size, both new
readers preferred bluecrest over pinroll in reversed orders. One
missed the warm head in pinroll, which is present. No claim of
improvement to the whole figure or the seated read.

At (490,670) the teacher is RGB 198 218 236. The old mint 153 212 185
becomes 202 237 239, still too green. One reader noted the thin pink
sweep. At (430,730) the teacher is 250 231 240 and bluecrest is
215 240 240. Trace the pale sweep across both crests back to the
background and the fabric before attributing it to a third light.

## Reproduce

Run `bash docs/evidence/2026-12-24-forklight/review.sh` from the root.
Check metrics are alarms only. Three new isolated builds each passed
11 tests and duplicate PNG checks. rim.py checks proper edge crossings
and shared row spans. It cannot exclude all tangencies. verify.py
checks native and enlarged review panes, canonical SVG equality after
excluding only the two controlled paths and gradients, and matching
fields across treatments. With either warm path the cool toggle changes
only the rectangle [398,554) × [632,783). A final refactor reads the
warm head from the projected axis before colour remapping. Fresh
replays matched all light data and both affected SVGs byte for byte.
