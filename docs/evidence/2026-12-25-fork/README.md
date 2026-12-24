# Can the sleeve show through a single rooted lock?

Keep the shoulder covered before the tips separate. Compare against
[droop and hidden](../2026-12-25-taper/README.md), which put the entire
front lock on either side of the sleeve. Leave the rear fall, arm and light alone.

* Fork divides the section 60/40 at station 11 of 48. Split the parent triangle
  so each daughter shares its entire joining edge. The short tip turns in and
  narrows to station 17. The long tip bows out by 0.34 section widths and
  rejoins the original guide at 24. The cuff keeps the old tail.
* Flaretip opens earlier at 9, ends at 16 and increases the sweep to 0.55
  with less inward turn. This tests a wider opening as a package.
* Whisper keeps fork's mesh. Suppress the short tip's outer line and begin
  the long inner line at the guide. Only those two SVG paths change between
  them. The native difference fits inside [869,919) × [480,623).

## What shows through

At chest turn 31°, measure lost visible area against removing both daughters.
The last columns are geometric spans in native units between projected edges.

| Plate | Sleeve covered | Cuff covered | Gap at 505.5 | Gap at 535.5 | Edge F1 | Colour distance |
|---|---:|---:|---:|---:|---:|---:|
|1083 droop|5545.69|117.08|—|—|.332|38.3|
|1085 hidden|0|0|—|—|.331|38.6|
|1089 fork|4589.11|20.86|13.40|29.70|.335|38.1|
|1090 flaretip|3462.34|9.23|32.95|47.04|.332|38.4|
|1091 whisper|4589.11|20.86|13.40|29.70|.335|38.1|

Across 26° through 36° at integer turns the three quarter-division probes
per row hit the sleeve in both geometries (132 rays). This samples the opening.
The nearer row at 505.5 spans 11.88–15.33 or 31.23–34.87 respectively.
Both meshes have one boundary, paired joins and consistent facing. The short
tip ends at least 23.22 or 33.07 above the upper cuff. No arm or palm area
lost, one continuous arm outline, minimum sampled pen clearance 3.26.
Other surfaces retain the droop digest at 31°. Fork and whisper match in
the seam audit across all turns.

Colour runs provide a separate check after ink. At row 465 the reference
has continuous blue from 856–911. Fork keeps that continuity (843–907),
flaretip already divides it. At 505 the reference has runs 864–878 and
890–917 before the rim. Fork has 861–875 and 888–917. Droop merges them,
hidden loses both. At 535 the short fork tip is already thin (868–872
against 871–881). A threshold can miss a fine tip or count a stroke.

## Nine independent readings

The three report bundles all flagged the diagonal blue ribbon and flat
clothing. Their identical detail plates start at (0,736), (544,544) and
(288,896). These show train and fold, bow over torso and opposite sleeve,
and teal train under pink marks. The middle window contains 5,625 units
of visible ribbon. None tests the split. A perceived crease in the third
window needs a mark audit since the whole support is teal skirt.

* Enlarged 06 in order 1090/1083/1089/1085 favoured fork narrowly over
  droop. Reverse order favoured hidden for sleeve exposure and found the
  short fork tip blunt. Both found flaretip crowded or angular.
* 1089/1091 weakly favoured whisper. Reverse order very weakly favoured
  fork. No reliable ink preference.
* Whole 1089/1085/1090/1083 weakly favoured droop and flaretip. Reverse
  order preferred flaretip by little. Both still saw a stiff upright pose,
  simplified face and clothing. Scale judgements conflict across reports.

Keep fork as a construction example. No whole promotion. The wider opening
loses shoulder continuity and the two whole reads barely distinguish it.
Return to the bow tail. Check whether the visible diagonal belongs to its
sheet or to edging before changing the hang. The prior
[axis study](../2026-12-24-axis/README.md) cautions against adding lean.

## Reproduce from the repository root

```bash
set -e
r=$(mktemp -d "$PWD/.tmp/fork.XXXXXX")
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
o=docs/evidence/2026-12-25-fork
for v in droop hidden fork flaretip whisper; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
done
bash docs/evidence/2026-12-25-taper/pairs.sh "$r" "$r/read" fork
py=.venv/bin/python
"$py" -B "$o/ink.py" "$r"
for v in fork flaretip whisper; do
  export PYTHONPATH="$r/$v/$p:$r/$v"
  "$py" -B docs/evidence/2026-12-24-proportions/audit.py
  "$py" -B docs/evidence/2026-12-24-lockdepth/contact.py
  "$py" -B docs/evidence/2026-12-24-sleevewind/clearance.py --guide
  "$py" -B "$o/seam.py" >"$r/$v.seam"
  if [[ $v != whisper ]]; then "$py" -B "$o/window.py"; fi
done
cmp "$r"/{fork,whisper}.seam
```

## Follow the diagonal back to its support

Run `"$py" -B "$o/ribbon.py" "$r/fork/$p/artwork.svg"` after the replay.
Within [544,672) squared, quarter-unit scan integration gives 2220.87 blue,
3349.06 rose and 54.68 darker rose before ink. Total 5624.61 agrees with
the region count. Unit steps give 5622.51. The perceived blue diagonal
accounts for only about 39.5% of this visible bow surface.

For each round stroke, include whole segments whose boxes intersect the
square expanded by the pen radius. A connected sweep adds at most width
times length after its initial disk. Even summing overlaps and including
the left turn gives under 724 square units. Ink can affect apparent weight
but removing it cannot reveal the layers behind opaque fill. This does
not establish which folds lie underneath. Separate the two ends of the
strip and test their depth against the blouse before changing the pose.
