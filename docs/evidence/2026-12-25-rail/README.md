# The raised binding inside a fixed silhouette

Can the lining turn up without pushing the apron toward the forearm?
[The pinned edge](../2026-12-25-hitch/README.md) preserved the silhouette
but reversed 96 front triangles at rest. Two explanations lead to
different predictions. An uneven stretch might respond to redistributing
the interior rows. A crossing perimeter will defeat even a free interior.

## Where the cloth can turn

Starting from pin, propagate the lift from belt to binding with powers
1, 2 and 3 (linear, ease, late). At rest 171, 133 and 122 loaded-side
front faces have nonpositive projected area. Blending toward straight
chords leaves 77. Harmonic relaxation (equal, grain, spring) leaves
81, 88 and 57. Spanning from the outer tuck bank with different shares
of side curvature (ray, bow, rib) leaves 75, 109 and 74. These failures
alone cannot rule out other interior distributions.

Cutting from column 53 at the belt (panel) or tuck end (gusset)
gives a self-intersecting polygon. In both new profiles the latter
boundary crosses itself twice in all nine hip positions. Changing only
its interior cannot give a simple projected disk. Moving the division
inward to 48 (inner) clears the winding and flank intersection checks.
Use 50 halfway between the pull at 48 and the short gather at 52,
leaving both the mark and the gather intact.

Below the gather's end at row 24, walk the inner division to the
binding, return along the thigh and close across the gather's end.
Ear clipping uses the actual 3D rim vertices. The 92 edges enclose
90 triangles in place of 896. Interior grid samples here are now guides.
Use faces() for depth and reattach any future interior marks to those
triangles. This is a view-dependent construction. A change of view or
a continuous animated turn would need new checks for diagonal changes.

Insert keeps pin's normalized lift q⁴(1−q), peaking at 4/5 along the
rising branch. Crest uses q⁶(1−q)², peaking at 3/4 and returning with
zero slope. Neither moves the outer seam. With hip offsets in {−8,0,8}
on both axes and depth compensated by −dx, both preserve the hanging
loop, train and attachment edges. Internal directed edges cancel.
No loaded-side reversals or transverse flank crossings. Both pass
19 arm poses, nine grasp checks and 15 knee checks.

## What changed in the drawing

| study | teal gap at y=740 | pale lining at x=775 after ink | edge F1 | colour distance |
|---|---:|---|---:|---:|
| teacher | 48 | 755–802 | — | — |
| 1044 recede | 47 | 797–828 | .325 | 39.5 |
| 1048 tuck | 20 | 771–828 | .325 | 39.4 |
| 1052 insert | 47 | 767–828 | .324 | 39.3 |
| 1053 crest | 47 | 773–828 | .325 | 39.3 |

The pale runs agree at G−R thresholds 15 and 20. Thresholds 30 and 40
exclude the study lining itself. The lower end still hangs too far down
at this station. The upper gap survives but the skirt still reaches
the arm around row 783 and opens again for five rows before the wrist.
Metrics serve as breakage alarms only.

Two fresh report reads flagged lost folds and hair against the arm.
All three squares are byte-identical to recede. Only (896,544) includes
hair, cuff and arm. (0,736) covers train and cream fold, (288,896)
train under the lights. Shoulder and bow identifications in those
last squares cannot locate a defect.

Two fresh readers of the crop (470,580,520,420), in opposite orders,
favoured the new pair for the separate blue return. One slightly
preferred crest. Both still saw one smooth waist-to-skirt mass.
Two other readers of the whole pairs in opposite orders gave a weak
crest preference and no reliable winner. Both saw an upright pose
and lost diagonal flow. Keep crest as a construction control only.
Next isolate the torso axis from the diagonal made by shirt overlap
and gathered cloth, holding head, hand and seat landmarks fixed for
the cloth comparison. No promotion or gate claim.

## Replay

Two fresh builds, 22,695 faces each, controls reused. Each pair of
native check images matched byte for byte. From the worktree root run

```bash
set -e
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/rail.XXXXXX")
o=docs/evidence/2026-12-25-rail
i=docs/evidence/2026-12-25-azure
for v in recede tuck insert crest; do
  bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v"
  .venv/bin/python -B "$i/gap.py" "$r/$v"
done
bash "$o/probe.sh" "$r"
bash "$i/pair.sh" "$r" "$r/read" rail
.venv/bin/python -B docs/evidence/2026-12-25-hitch/section.py "$r" recede tuck insert crest
```
