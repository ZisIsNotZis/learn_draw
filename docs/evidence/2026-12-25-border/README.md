# Which leaf carries the blue edge?

The [waist and fold study](../2026-12-25-bias/README.md) left a dark
arc below the end of the facing. A thick line on a free edge would
spread equally on both sides and stay the same width through a turn.
Instead give the cloth a stripe. It should narrow in projection,
disappear behind another leaf and follow the raised knee. Use the same
navy on both supports and keep crest's line work throughout.

## Cloth and motion

* **Lipband** binds the last three material intervals on a six-interval
  return. Both sides of this half of the leaf take the dye.
* **Trainband** hangs an arch from the knee thread to the hip selvedge.
  It drops half a knee pleat length at midspan. A strip 1.5 rows wide
  follows that arch in material space. Split the parent triangles along
  the two dye boundaries and interpolate all three coordinates on the
  existing faces. The stripe does not float above the pleat.
* **Twobands** uses both. This tests whether the lower arc and the
  upper one have separate supports. A visual match could not establish
  how the depicted garment was actually made.

Nine hip and fifteen knee samples include neutral twice. In each,
the 144 dyed train triangles and the plain fragments conserve oriented
area in every parent triangle. New points lie on their parent planes,
interior edges cancel within each parent, and the facing retains every
triangle and its seam. The knee test uses parent cell indices before
colour subdivision. All fifteen positions retain twenty reverse faces
and two exposed crease runs without a transverse crossing in the pleat.

At fixed knee height a 24-unit lateral sweep moves the train root from
468 to 492 and the nearest free-facing station from 453.84 to 474.58.
At fixed knee x a 16-unit drop carries them down 14.43 and 14.80 units.
These are coupled but distinct cloth paths. The test covers discrete
motions, not an animation or a full range of poses.

## Why the upper band missed

At x540 the navy runs in the teacher occupy y870–891 and 931–951 under
the stricter colour test. Lipband exposes only y911.5–912.9 of its new
pigment there, under the old pen. Twobands leaves one substantial
post-ink run, y916–941. At x740 lipband instead exposes y779.8–825.0,
consuming the light inset. The two supports do not take turns as
expected.

Cast a ray through the midpoint of the upper teacher run at x540.
Among lower garment parts it meets interval 2 of the seated leaf at
column 26, with the train behind. At (740,783) it meets interval 13
of the free return in front of interval 2. Colour on the latter would
leave the return pale. At (500,850) the only support is train. This
diagnosis predicts where changing leaves can and cannot work.

**Seatband** moves the same three intervals of dye onto the sewn
leaf after the two-interval seam allowance. **Pairedge** combines
that construction with trainband. Neither uses a visibility cut.

## The light interval is the wrong side

| version | x540 navy after ink | x580 navy after ink | F1 / distance |
|---|---|---|---|
| teacher | 870–891, 931–951 | 899–920, 939–951 | — |
| 1053 crest | none | none | .325 / 39.3 |
| 1064 lipband | none | none | .325 / 40.0 |
| 1065 trainband | 916–941 | 931–951 | .325 / 39.3 |
| 1066 twobands | 916–941 | 931–951 | .325 / 40.0 |
| 1069 seatband | 867–899 | 894–906 | .328 / 39.3 |
| 1070 pairedge | 867–899, 916–941 | 894–906, 931–951 | .328 / 39.3 |

These sections use the stricter green cutoff (78) and at least six
consecutive samples. At 82 the teacher's first interval at x540 ends
two rows later and the lower one at x580 starts one row earlier.
The other table entries persist. Colour does not identify cloth.

Follow the three visible material points at x540.5 and y880.5, 908.5,
936.5 by their original barycentric coordinates, testing the nearest
lower garment triangle at each new projection. In all fifteen knee
samples they remain exposed in order, navy facing, mint facing, navy
train. A 16-unit vertical knee sweep at fixed x moves the three down
11.4, 10.4 and 8.0 units. But at x540 the teacher shows cool blue at
895–929. Pairedge has mint at 901–908. The sewn leaf is still front
facing there. Dye on the free return cannot turn it over.

At x490 the teacher has one navy run from 812 through 923. At x500 it
opens around blue at 880–891, widening to 879–911 at x510. Pairedge
instead carries an earlier blue return to y821 at x500, followed by
exposed train and then mint. Test whether the two arcs are banks of
one folded border meeting beside the lifted knee. Compare a true
reverse on the hanging side with the separate train stripe while
preserving the earlier blue opening near x450. The teacher does not
settle how many pieces are sewn here.

## What the readers could tell

Five independent report reads still found a rigid torso, simplified
locks or a rounded lap. One pairedge read allowed standing. The 128-unit
windows start at (896,544) on hair, cuff and arm and (0,736) on cream
fold and train. The third is train under lights at (288,896), except
for lipband and twobands where it moves to the actual facing at
(288,736). Shoulder and bow labels in these last two windows are
unreliable. No hand or head geometry changed.

Two pairs per group compared enlarged laps and whole frames in opposite
orders. First group 1065/1064/1053/1066. One lap reader preferred the
pale inset of crest and trainband, the other tied. Whole reads gave a
weak crest/lipband preference and no firm ranking. Second group
1069/1053/1070/1065. One lap reader rejected the extra dark band in
pairedge, the other favoured seatband but attributed its wedge to
crest too. Whole views gave a tie and a slight pairedge preference.
Neither comparison establishes a whole-picture gain.

As a separate legibility test, two fresh readers each saw only the
teacher, crest or pairedge. All six described sitting with an upright
or slightly inclined torso. The teacher also leaves the seat, leg
arrangement and hand contact uncertain. This small sample supports
separating a recognizable seated pose from the reference's specific
twist. It cannot certify matching anatomy. Keep pairedge for the two
arcs, crest for the untreated cloth and shortloop as whole control.
No promotion.

## Integrity and replay

Five fresh builds each passed 11 tests (205, 204, 201, 170 and 173 seconds in ID order). Each pair of native checks matched byte for byte. Crest was reused.
The three train variants split 22,695 faces into 22,903. All authored
ink paths agree. The extra cuts also changed the serialized outlines
of two fingers. At both unit and quarter-unit spacing the symmetric
difference in each finger's visible fill integrates to under 0.0002
square units, consistent with rounding of split segments. The train
and facing each change by less than 0.005 square units in total support.
Check visible fill independently of the pigment identity. The first
comparison of serialized band intervals failed exact equality. The
lipband discrepancy across the two builds integrates to 0.000563
square units at unit spacing. Seatband and trainband agree exactly at
those stations. These are sampled bounds, not continuous equalities.

From the worktree root, with fresh output directories and the reference
available only to external checks and comparisons:

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/border.XXXXXX")
o=docs/evidence/2026-12-25-border
i=docs/evidence/2026-12-25-azure
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
for v in crest lipband trainband twobands seatband pairedge; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
done
for group in border seat; do
  bash "$i/pair.sh" "$r" "$r/$group-read" "$group"
done
py=.venv/bin/python
"$py" -B "$o/exposure.py" "$r"
"$py" -B "$o/exposure.py" "$r" crest trainband seatband pairedge
"$py" -B "$o/turn.py" "$r"
for v in twobands pairedge; do
  export PYTHONPATH="$r/$v/$p:$r/$v"
  "$py" -B "$o/support.py"
  "$py" -B "$o/thread.py"
done
"$py" -B "$o/motion.py"
"$py" -B docs/evidence/2026-12-25-pleat/proof.py --parents
```
