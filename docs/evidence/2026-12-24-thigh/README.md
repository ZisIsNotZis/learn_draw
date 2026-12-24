# The knee edge and the crease · 24 December

Keep fanseat as a construction study, with thighturn as the order
control and tideline as the original pose. The two comparison readers
could not rank the four viable crops. Do not claim a visual win.

## Correct the correspondence before moving cloth

The [earlier observation](../2026-12-24-eddy/README.md) joined dark
samples on different contours. In the teacher the navy rim enters at
(430,771), then a crease runs into the cream area. At x500 two dark
samples are at y772 and 784. At x520 the silhouette is at 765–766,
with a separate interior line at 785–786. At x540 it is 758 versus
785–786. Inspect the teacher crop (155,650,605,310). The upper outline
dips into a hollow then climbs toward the belt. The pressed line
continues across the hollow. A single reversed slope was a false lead.

The study's upper boundary is the free edge of A-fold-cream from belt
to far knee. The light apron comes into view below it. Each pair below
gives the outer edge and the end of that visible cream strip. The
boundary underneath can be the dark train instead of the apron.

|Variant|x430|x480|x520|Failed poses / 33|PNG SHA-256 prefix|F1 / distance|
|---|---|---|---|---:|---|---|
|tideline|753–778|744–768|732–757|0|e09b80db5530|.323 / 39.9|
|kneerise|766–779|760–772|746–763|3|fa5b51d32a4c|.320 / 39.9|
|apronreach|753–769|744–759|732–749|0|43c87a57474e|.325 / 39.9|
|thighturn|766–775|760–768|746–756|0|04026d9b50d2|.325 / 39.9|
|spreadseat|766–778|760–772|746–764|6|6074c37292f9|.317 / 39.9|
|fanseat|766–774|760–768|746–759|0|4f8ca4730608|.324 / 39.9|

The last column is a breakage alarm. At x480 the train peeks through
under the cream strip in tideline, kneerise and spreadseat. The pulled
apron takes over in the other three. Even fanseat lacks the original
dip near x475. Moving the apron changes overlap but not this silhouette.

## Mechanical evidence

A preflight retaining one eighth of the original lift inverted two
triangles each on the train, facing and apron at the nominal pose.
Keep a quarter instead of half in kneerise. All nominal faces then
pass. Independently, apronreach draws the loose upper apron toward
the far knee with zero pull at the waist and binding. Combine them in
thighturn. Moving compression after the fan puts the cloth on its final
support in spreadseat and fanseat respectively. This order alone
increased failures. Both orders passed with the upper pull.

support.py tests 25 lateral knee positions and eight hip offsets. The
33 fingerprints agree across all versions for the train strictly below
the bend, waist row, transverse crease and falling crease. The bend
itself is not invariant. At nominal pose four train stations in row 22
move slightly because the knee line extends past the near knee. Each
crease junction stays exposed with one continuous transverse stroke.
The 15 additional combinations in tilt.py include five repeated lateral
poses and ten raised or lowered poses. Only kneerise and spreadseat
have reversed apron triangles in that set, at two poses each. Both
orientation checks exclude the intentionally doubled-back underskirt.
At the nominal pose overlap.py finds no transverse apron crossings
against the train or cream facing. This does not exclude tangency or
crossings in other pairs. Hand and cloth coverage agrees across all
nine hip positions.

## Independent observations

Each new draft received a fresh five-image review. Repeated issues
include a stiff upright torso, weak garment folds and heavy hair locks.
The windows at (960,576), (0,768) and (512,832) contain hair with arm
and cuff, cream fold with train, then apron, lining and train. Discard
shoulder or hat interpretations of the second. Both local comparisons
described a smooth, regular edge missing the reference's loaded bulge
or tension folds. One placed a shoulder in the lap crop, outside its
bounds. Of two readers of fanseat alone one saw sitting, the other
could not separate sitting, kneeling and suspension. Neither established
the support point. Keep the whole gate open.

Run `bash docs/evidence/2026-12-24-thigh/review.sh` from the project root.
The six isolated source replays matched the tested files. The native
review panes match the original images. Each new build received two
byte-identical PNG checks.
All five new builds passed 11 tests each.
