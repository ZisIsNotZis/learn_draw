# Which surface carries the cheek opening?

Rebase the [near ear](../2026-12-24-ringlet/README.md) onto
[softcoil](../2026-12-25-coil/README.md). Keep its shared jaw seam and
compare geometry alone. Run `bash docs/evidence/2026-12-25-ear/run.sh`
and repeat with `--dense`. No teacher, render, ink, colour scoring or gate.

At 32/−2 pair each visible ear sample with the first surface underneath.
All 4,805 dense pairs hit the **front** of the rear hair sheet. Its existing
reverse-side shade cannot explain the patch by itself. Save barycentric
coordinates on both surfaces. Follow the same material points through yaw
and roll, querying visibility separately with the ear present and absent.
The hair grid has fixed triangle order. Ear points follow their original
outline vertices. At the start each pair agrees to within 1e−7 frame units.

|yaw|roll|median separation|ear visible|hair visible without ear|visible hair outside ear|
|---:|---:|---:|---:|---:|---:|
|29|−2|0.57|4736|4394|0|
|32|−2|0|4805|4805|0|
|35|−2|0.55|4711|4677|314|
|29|1|1.78|4741|4778|919|
|32|1|2.13|4737|4772|1236|
|35|1|2.56|4728|4653|1526|
|29|4|4.20|4674|4797|2187|
|32|4|4.50|4658|4702|2468|
|35|4|4.88|4641|4597|2717|

Counts track only the original 4,805 pairs. Additional ear material emerges
as the curl moves. At 32/4 about half of the original hair samples would
show outside the ear. A fixed accent on the sheet would slide relative to
the jaw. This does not rule out a moving reflection or identify the teacher
from one view. Prefer the attached ear for a skin-shadow trial. Compare
against unchanged softcoil and isolate the rim stroke before adding details.

Two numerical checks mattered. Absolute projections in the existing overlap
helper reported a collision at a shared edge. Centring each separating axis
test on its own edge keeps both endpoints exactly at zero. No positive-area
coplanar overlap or transverse crossing remained in nine poses. Sampling
subtriangle centroids on slender triangles proved unstable (35/−2 gave
1/599 versus 164/2398 outside). Equal nominal spacing of 0.5 and 0.25 gave
79/1201 and 314/4805. Across all poses the two grids agree to within 0.3
percentage points on the outside fraction. These are point counts, not
projected areas after movement.

## Ear shadow and contact stroke

| Study | Native PNG SHA-256 prefix | Edge F1 | Colour distance | Coverage |
|---|---|---:|---:|---:|
|1025 softcoil|5badb2eace1c7a8c|.321|39.5|.735|
|1029 shade|b413bd9409b6014d|.324|39.5|.735|
|1030 rim|0e6c98d34b9fb69a|.323|39.5|.735|

Reuse the control. Both new isolated builds had 23,501 faces, no missing
objects or undeclared parts, 11 passing tests (179 and 178 s) and identical
native bytes on repeat check. Metrics are alarms only. Shade exchanges
299.909 square units of rear hair for ear. Only these two fill paths change,
288 native pixels in [760,784) × [289,337). Rim adds exactly one contact
stroke, changing 96 pixels in [763,785) × [306,338). Across nine poses one
run survives, with no hidden centres under the stricter depth check.

Both new frames recover two light islands at all three red cutoffs in the
[opening study](../2026-12-25-coil/README.md). At 180 the cream area stays
101 pixels. Pink has 211 in shade, 195 in rim and 296 in the teacher.
All three earlier pink probes still meet rear hair. The old earseat
attachment started at y283.5 and ended at 345.4. Raising the cheek with the
orbital band and projecting the jaw brought these to 271.2 and 340.0.
Reusing a seam does not preserve its image position.

Fresh Luna report-only reads 1029 and 1030 (one provisional each) flagged
arm stiffness, pose and simplified face. Verify the enlarged squares of side
128. At (896,544) hair, cuff and arm meet. At (0,736) there are cream fold
and train, at (288,896) train beneath lights. Shoulder, hat and bow
diagnoses in the last two windows are unsupported. Two local readers 1031a/b
saw teacher-left comparisons at 2× in table order and reverse. Two whole
readers 1032a/b saw the same orders at frame scale. All four tied all three
and reported a broad or frontal face. Whole reads still found an upright
torso. Keep shade as the simplest attached-ear study. No case for extra ear
detail or promotion. Shortloop remains the whole control.

## Where does the face look larger?

Count the eight-connected warm field containing (680,320) with R>200,
G>175, R>B+10 and G>B. This excludes detached skin and shadow. It is a
colour observation, not a measurement of skull size.

|Rows inclusive|Teacher|Shade|
|---|---:|---:|
|180–249|815|2260|
|250–299|3082|4479|
|300–349|5484|5872|
|350–379|1770|1322|

The warm field spans 152 versus 154 units horizontally, but starts at y226
versus 182. Counts are 11,151 versus 13,933. The excess persists at both
brightness alternatives and both red–blue gap alternatives, though the
strictest gap splits off part of the study around the eye. Above y226 the
599 study samples include 240 blue and 302 rose counterparts in the teacher.
A uniform pink band would miss the blue overlap and the [previous
band](../2026-12-24-brow/README.md) had no stable preference.

At the near eye, isolate pale runs using R>220, G>210, B>210 and |R−B|
at most 15 or 20. At both settings two large components flank the teacher
iris and only one flanks the study iris. At y275 the teacher has x706–715
and 755–770 plus a small fleck. The study has 700–716. Before ink the
study sclera ends at 717.45, pigment meets lower lid at 754.26 and skin
continues to the curl at 773.64. This points to an aperture problem worth
separating from gaze. Pale colour alone cannot identify every teacher pixel.
Test opening the outer corner versus shifting iris pigment relative to the
pupil. Hold the gaze pair fixed and check [lid closure](../2026-12-25-globe/README.md)
across turns before rendering.

### Reproduce from the repository root

```bash
j=docs/evidence/2026-12-25-ear
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/study.XXXXXX")
for v in softcoil shade rim; do bash "$j/render.sh" "$r" "$v" || exit; done
py=$PWD/.venv/bin/python
PYTHONPATH=$r/rim/$p:$r/rim "$py" -B "$j/ink.py"
"$py" -B "$j/verify.py" "$r"
"$py" -B docs/evidence/2026-12-25-coil/window.py image.jpg "$r"/{softcoil,shade,rim}/check1/draft-fullres.png
for v in cheek field; do "$py" -B "$j/$v.py" image.jpg "$r/shade/check1/draft-fullres.png"; done
"$py" -B "$j/outer.py" image.jpg "$r/shade/check1/draft-fullres.png" "$r/shade/$p/artwork.svg"
```
