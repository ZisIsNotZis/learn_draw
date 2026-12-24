# A corner in the rose ray · 25 December

Can a longer falling facet uncrowd the dark wedge enough to change how
the sitter reads? Use [999 shortloop](../2026-12-25-petal/README.md) as
control. In 1005 rayturn the outer bank continues one station beyond
its original left turn, reaching outward by one half-width of the band
before returning. Keep the spectrum anchored to the incident ray and
round the corner with the same tangent construction. The ray stays
independent of the sitter. No visibility cuts.

## Isolation and result

The leftmost vertex moves from (225.39,843.24) to (216.97,895.18).
Only x changes at samples 91–106 of 132. Neither rim has a proper segment
crossing. Remove the rose path data and both SVGs match byte for byte,
including all inks, gradient stops and axes. A first check incorrectly
assumed all raster differences would be inside the corner. The full
difference bounds are (217,706)–(418,965), exclusive end. Outside the
changed segments and their two neighbours (216,840)–(310,966) the
maximum channel change is 2/255. Keep that distinction in verify.py.

At y890 the teacher's long dark interval spans x56–206. The control
spans 48–265, the trial 48–216. The two sides now turn at similar heights.
In the adjacent cell x256–511 y864–943 the light covers 64.81% of the
cell on the train, up from 58.06%. This leaves even less dark visible
there. Matching the direction of one turn cannot settle the composition.

* Fresh check reads r1005a/b both flagged simple hair and face, changed
  hat and arm, broad smooth lower clothing and a diagonal cutting the
  pink. Verified 128-square windows begin at (896,544) hair/cuff/arm,
  (0,736) pale fold and train, (288,896) train under lights. No collar
  in the second or bow in the third. At (387,936) the knee valley under
  the rose is RGB 220/107/115 against 223/136/151 four units above and
  below. The ink remains visible through the light.
* Whole comparisons r1006a/b (999 then 1005 and reverse, teacher last)
  tied for gesture and composition. One attributed extra pink to 999,
  contrary to the direction of the actual extension. Both found the
  lower figure dominant and the head and clothing simplified.
* Independent 2× comparisons r1007a/b in the same two orders also tied.
  Both pointed to a smooth dark upper boundary and missing overlaps.
  Native panes verified against (0,704,512,320), teacher left.

Retain 999 as control. Keep 1005 as a construction example only. No
whole rubric advance or promotion. Rechecking the proportions study
gives teacher/trial binding extremes (428,20)/(428,17), cheek spans
642–742/641–740 at y345, waist spans 603–749/606–753 at y700 and wrist
790–827/796–825 at y830. These samples do not support a global resize.

## The missing top of the opening

At five-unit stations in x100–299, the first dark run of at least 12
pixels (L below 100) occurs at y795 in the teacher and y820 in the trial.
At y810 the teacher exposes x170–232. The draft cream facing spans
88.5–284.5 there, with the rose starting at 234.8. At y820 the cream
ends at 187.5 and the train emerges until 274.7 under the rose starting
at 231.8. These pre-light boundaries establish that moving light alone
cannot expose the missing dark cloth. Test earlier release of the upper
cream facing over the far knee while preserving the turn, lower return
and supports. Check surface intersections before rendering.

## Reproduction

Run `bash docs/evidence/2026-12-25-ray/review.sh` at the worktree root.
An optional existing run directory reuses builds and control checks.
This study reused the verified 999 build and checks. The new isolated
build had 23,406 faces, no missing objects or undeclared parts. Both
native checks matched byte for byte per draft.

|draft|edge F1|colour distance|coverage|PNG SHA-256|
|---|---:|---:|---:|---|
|999|.320|39.4|.736|4c9bf7f661eff00e82c53f166d2da36aaccf0609c8abc39f0ea5034430012470|
|1005|.322|39.0|.740|835fc7034063bc4a85fe77b1d49e5be427b042765a09ec1299faadb906a60fd5|

The new trial passed all 11 tests in 164.198 seconds.
