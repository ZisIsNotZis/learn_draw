# Coil · a seated bend against a fixed hand

After [seven matched comparisons](../2026-12-27-tide/README.md), test a
deliberately different pose. Can readers tell that the sitter brings her head
toward her knees and turns across her planted arm? Does this clarify emotion
and weight? A readable variation could still fail the copy.

Run `bash docs/evidence/2026-12-27-coil/replay.sh .tmp/new-coil` from the
worktree root with an unused destination. Apply coil.patch after Fan. Control
36 reuses Fan. 75 is Coil, SHA256
`d696e6cffecb08f440013861dc6d1043e17088496e35134ac5731752bce424bc`.
No teacher in either build. Identical SVG and repeated check raster, 11 tests
in 182.705 s. Edge / distance alarms 0.260 / 43.4 vs 0.433 / 27.4.
Report regions at (960,320), (576,256), (704,256), side 64.

## What moved

An eight-degree swing over the hip supplies the projected advance.
Chest yaw 31 → 40°, head yaw 32 → 40°, nod 12 → 21°. The wrist stays
on the train while the elbow solves for constant projected lengths. The
forehead tangent levels as the crown tips, the first hair guide travels with
the hat, and the binding takes up the shoulder shift at the yoke. These
addressed an intersecting brow shadow, escaped brow, brim penetration and a
second sliver of binding at intermediate chest angles.

The first version spread the knees by 22.4 px at maximum bend. The lining
intersected itself in 28 triangle pairs. Holding heights at rest still gave
27, moving either knee alone gave zero. Keep projected width and carry
both knees inward by 12.4 px with opposite elevation changes. Five samples
across the closed expression pass motion.py including face containment, eye
and mouth visibility, selected cloth and hair intersections, both arm lengths
and less than one pixel of wrist travel. This samples one motion, without
certifying arbitrary combinations or proving a physically loaded hand.

Native colour centroids with search windows widened to include the new pose.
The old left pupil window was empty. These are measurements of colour regions.

| image | eye line | pupil span | bow x | cuff x | wrist x |
|---|---:|---:|---:|---:|---:|
| teacher | −1.2° | 95.8 | 690.5 | 877.6 | 811.2 |
| Fan | −1.8° | 92.6 | 692.2 | 879.4 | 812.3 |
| Coil | −9.0° | 83.3 | 664.0 | 846.9 | 810.6 |

## Reading and decision

Two independent native readers, opposite order, recognised one sitter
and a lower head in 75. A saw 75 curled, tired and less clear than 36.
B saw 75 more upright with better arm contact. Neither could explain
the cloth load. Both read a hanging hand. The free reviewer saw worry
and a lowered gaze, then flagged a squint, heavy hair across the eye,
frontal face and compressed lap against the teacher. Greater yaw in the
model can coexist with a more frontal read.

Both comparison readers found the seated figure with upper-right head,
coral shard, RGB 127/204/191 and x717 twice. Both saw blue, mint, ivory,
pink and cyan. A started with 75 and preferred 36 for placement. B
started with 36 and preferred 75 for affect despite the squint. Only B
credited shy eyes on 75. Both withheld E6. A initially failed D5 on both
for a supposed central hand. At y665, x650 is bodice between two panels
in Coil, far arm x575–603. At y890 four separate finger runs start at
842, 853, 860 and 866. Asked about the low hand alone, A passed D5
on both. B found its fingers skeletal. No axis gap reaches two.
Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-27-coil/checklists.txt`.
Both 3.5/5/5/2.5/3.5/3. No promotion.

Retain the bend as an engineering stress case. Lowering the head is
legible, loaded posture is unresolved. The two changed together and
we cannot assign the gaze effect to one control. Preserve the teacher's
eye line and the original contact. Test the competing explanation that
the broad unbroken lap silhouette and ends of the hanging panels erase
the direction of force across the waist. Check panel ownership, visible
continuation and independent descriptions of support before extending
this motion to other subjects.
