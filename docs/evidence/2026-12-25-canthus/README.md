# What opens the temple side of the eye?

The [cheek study](../2026-12-25-ear/README.md#where-does-the-face-look-larger)
found pale runs on both sides of the teacher's near iris. Hold the gaze pair,
reflections, brow, face outline, ear and camera fixed. Cross two changes.

* Reach carries the temporal half of the aperture, lid seam, fold and lash
  outward together. In local horizontal eye units add half the sine of yaw
  times the squared positive part of the coordinate. The two halves meet
  with matching tangent at the centre.
* Bank brings the near blue and rose pigment centres 65% of the way toward
  the pupil, using the earlier crown lean fraction. The crown still leans
  from the new centre. A change in perceived gaze is possible even with
  unchanged pupil geometry.

| Study | Nasal / temporal exposed sclera at y275.5 | F1 / colour distance | Native SHA-256 prefix |
|---|---:|---:|---|
|1029 shade|17.03 / 0|.324 / 39.5|b413bd9409b6014d|
|1033 reach|17.03 / 3.96|.324 / 39.4|6e31572c677a7689|
|1034 bank|10.41 / 4.88|.322 / 39.5|8062a90415177dc7|
|1035 both|10.41 / 10.43|.322 / 39.5|50ebee184ee09b54|

Intervals come from clipped SVG fills before ink. Coverage .735 throughout.
Metrics serve only as alarms. All three new builds omit the teacher, have
23,501 faces, 11 passing tests each (197–200 s), no missing objects or undeclared parts, and identical native
PNG bytes on two checks. All four exported pupil and glint paths are
identical across frames. The first pigment-only audit expected three fills.
The face fill is also resegmented. Half-unit scan integration gives less
than .001 square unit change in each pigment comparison and all changed
pixels lie within the near eye region.

## Turn checks

Across yaw 29/32/35 and roll −2/1/4, through the near pupil parallel to
the orbital axis, signed outer clearance ranges from −1.85 to −0.87 for
shade, 4.46–4.71 for reach, 5.07–5.40 for bank and 10.41–11.96 for both.
A negative value means pigment extends under the lid. After visibility,
no exposed pigment lies beyond the opening. All glint perimeter samples
remain inside the iris and pupil and glint are fully visible. The upper
lash meets the iris above the pupil centre throughout. Across the sampled
pupil width, minimum overlap in the rolled frame is −2.25 for reach and
+2.03 for bank and both. The former can separate near one edge.

At 29/4, one of 51 near lash vertices (ridge index 28) extends outside
the cheek in reach and both. Clipping against the face leaves .00039
square unit of visible lash outside. The eye and upper lid stay inside.
A free lash can extend beyond skin. Retain this observation for wider
turns and do not cut the outline manually.

## Blind comparisons

Three provisional report-only reviews (1033–35) note blunt hair, simplified
eyes, sleeve and hands and stiff pose. The three enlarged windows are
byte-identical to shade. The 128-square at (896,544) contains hair, cuff
and arm. At (0,736) the two surfaces are cream fold and train. At (288,896)
there is train beneath light. Neither shoulder nor bow belongs to the last
two windows. Claims of a displaced whole body are inconsistent with the
localized changes between these trials.

Fresh Luna readers saw teacher-left pairs in table order and reverse.
At 3× (1036a/b) one slightly preferred reach and the other preferred shade
and ranked reach last. Both saw overly round eyes and teal upper irises.
At native head scale (1037a/b) one slightly preferred bank, one tied all
four. In whole frames (1038a/b) one gave both a marginal advantage, one
tied all four. Both still saw an upright pose and frontal head. No stable
winner or passed gate. Keep shortloop for the whole drawing.

## The cost of shifting pigment

At a channel gap of 35 the largest rose component in the near eye window
centres on (736.0,283.6) in the teacher, (736.1,282.3) in shade,
(736.6,282.5) in reach and (729.3,284.5) in both pigment trials. Bank
therefore moves the rose away from its previous relationship to the pupil.
The far rose already sits farther right in the draft (643.9 versus 636.5).
Do not infer equal shifts in the two eyes. Keep reach to test the opening
without that pigment displacement and both as a wider-white comparison.

The cool component median in **both** teacher eyes is RGB 65/108/176.
All drafts use 39/96/107 from HAIR_DEEP. These windows can include hair,
especially at the far temple. At (735,264) the teacher is 67/109/181 and
the four drafts are 39/96/107. This corroborates the colour diagnosis.
Test a distinct blue upper iris at fixed geometry on shade and reach
before attributing the apparent roundness to lid height. Keep the rose,
highlights and lash unchanged. If the reads tie, return to whole gesture.

## Replay

The recorded run checked isolated source copies first, then compared
their figure modules byte for byte with the clean builds. Shade was reused.
The following rebuilds all four from the repository root.

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/canthus.XXXXXX")
t=docs/evidence/2026-12-25-canthus
for v in shade reach bank both; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
  bash "$t/pose.sh" "$r/$v"
done
bash "$t/plates.sh" "$r" "$r"
.venv/bin/python -B "$t/palette.py" image.jpg "$r"/{shade,reach,bank,both}/check1/draft-fullres.png
```
