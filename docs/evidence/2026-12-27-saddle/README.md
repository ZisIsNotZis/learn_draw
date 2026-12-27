# Saddle · can a loaded hem explain the pose?

48 reuses [Fan](../2026-12-27-fan/README.md). 92 adds the [material pull](../2026-12-27-panel/README.md)
and Saddle. Raise the forward knee by one ninth of knee separation,
release the depression over its crown and gather cloth between heel
and first index bend. Hold the hip and gaze. The belt and drape
follow the thigh. This tests a combined gesture.

Run `bash docs/evidence/2026-12-27-saddle/replay.sh .tmp/new-saddle`
from the worktree root with an unused destination. Run compare.py
with Fan and Saddle build directories. Run
`.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-27-saddle/checklists.txt`.
Two matching teacher-free SVG builds and two matching check rasters,
11 tests in 194.245 s. SHA256
`301930341f40f2f1552692d6556316a4f38482233372d97a3e9477acc7f0f04f`.
Edge / colour alarms 0.413 / 29.3 vs 0.433 / 27.4.

## The overlap changed

Native sample centres above the train, before ink and lighting. Zero lift
already has the new cloth pocket, gathering and relief.

| version | palm | thumb | palm over air |
|---|---:|---:|---:|
| Fan |110|422|804|
| zero lift |288|451|606|
| half lift |261|458|552|
| full lift |236|461|490|

The bulge puts the whole thumb over cloth in all three samples. Lifting
the knee reduces the projected palm. Keep the historical air-under-thumb
test on Fan and Coil. Import its measurement separately and check the new
relationship in arc.py. At nine hip offsets, removing the palm exposes
188–280 square units of cloth. The index is 38–41% visible. The exterior
ink connects from arm to palm to little finger. The index touches the
valley, then turns behind the train. No transverse crossing detected.

Report panes at (448,768) and (384,768) meet the exposed dark skirt
between x426 and 480 at y792. The pane at (640,896) meets the returning
hem at x659 on its first row. The eye band is unchanged. The first raster
change is at y373. At y665 the central light shapes are panels and shirt,
with far arm ending laterally at x606. At y888 four finger runs begin at
841, 854, 861 and 866. This contradicts attribution of the shirt to a
central hand. Keep the perceptual report.

## What readers saw

* Independent native reads in opposite orders both favoured 48 for
  continuous drape. One saw a seated or reclining figure, the other
  sitting or crouching. Neither could infer a grip or clear support in
  92. Both recognised the same person. Free comparison flagged stacked
  edges, stiff hair and a heavy angular hem.
* Both primary readers and the arbiter found RGB 127/204/191, x717 at
  both tolerances, a seated figure with upper-right head and coral shard.
  Both primaries saw mint, blue, navy, ivory, rose and lavender. Both
  saw the low hand crossing, neither the panel crossing. B confirmed
  D5 on the low hand alone. A started with 92 and narrowly preferred
  its articulated skirt. B started with 48 and preferred its simpler
  folds. B saw a floating crosshatch in 92 near x760–830 y890–970.
* C on 92 split 5/3. Third reader passed all items and intentional
  contour. D split 2/4 on both images. Third reader missed eye shape
  and alignment only. No reader scoring D recognised the target affect.
  Scores 48 **4/4.5/4.5/3/4/2.5**, 92 **4/4.5/5/3/4/2.5**.
  The C increase comes from arbitration after a downgrade. Neither
  paired reader raised C. Keep Fan. No promotion.

## Why the shading broke

banks.py finds three edge-connected islands per colour, each of 2, 4
and 6 triangles. These fall in x743–879 y887–971, consistent with B's
location. Thresholding facet slope broke the diagonal into steps.
Separate unscored ribbon.patch divides each face at the material course,
then tapers light and shade to zero at both ends. It gives one connected
strip per colour, 36 triangles each. Both tile their parent planes across
nine hips. Contact, full sampled crease visibility and three lift probes
still pass. This is a geometric correction only. Retire the facet treatment.

Greater projected contact alone did not clarify action. Keep the original
lap. Inspect how the orbital opening frames the iris and how it relates to
the cheek and brow. Preserve the pupil chord and head placement lost
in the bent variant.
