# Where the apron turns back · 24 December

Keep **bridgefold** for further study, with carryloop as its paired control.
No figure pass. The [gesture study](../2026-12-24-gesture/README.md)
found four dark crossings where the teacher had one. At x=680, follow
the actual visible marks in lashdepth. Pull 24 passes at y=767.38. A
single continuous trim crosses at y=808.07, 855.78 and 921.37. The seam
passes at y=796, 864 and 907 on columns 57.3, 49.6 and 44.7 of 64.
The free fold crosses only once at 930. The double return is already
present on the apron before any lining turns back.

## A useful counterexample

Reopen the original at (390,675) size 490 × 349. The return is real.
It starts farther toward the wrist. On the reference at x=680 light
fabric persists to y=936 after a fine crease. At x=710 a dark binding
gives way to blue at 820–844, then light again at 849–925. At x=730
the blue extends from 801 to 870, at 750 from 786 to 897. Removing
all turns satisfies the first section and destroys the other two banks.
The reference also has a separate blue return at x=450, y=796–821.
These are palette runs in sections.py, not anatomical labels.

|Construction|Test and result|
|---|---|
|freegrain, hiprest|Release the inward gather at the hip. In the latter, rest the side seam on the hip ridge. The facing now crosses the forearm or palm respectively in all nine hip positions. Reject both despite passing the unit suite.|
|hanggrain, hangrest|Taper lateral spread from the low point to the side seam. Both clear the limb. Neither has a return on the rising seam.|
|carryloop, hitchloop|Restore the gather, fan the apron over the loaded thigh by one sixth of knee-to-hip span. Carry increases from belt to seam and from knee to loop. The second lifts the side higher. The facing follows the nip and exposes the train through it.|
|bridgefold, bridgehitch|Let the free edge hang vertically past the hollow until the rising cloth overtakes it. Distribute extra width on both leaves of the folded facing, pinning seam and trim. Each differs from its preceding mate only in the underskirt grid. All authored marks stay fixed.|

At x=750 the carryloop facing covers y=791–832 and 879–920 with dark
train between. Bridgefold covers 791–920 continuously before ink. After
ink the blue still breaks at 884–901 where the trim runs down and back.
The teacher has no such internal stripe. The raised alternative loses
the lower part of this opening. At x=680 the bridgefold trim now
crosses only at 930 and pull 24 ends at (703,776), so the earlier
fine crease is no longer there. Raising the side or removing the turn
does not solve that. At x=450 the blue return survives but sits under
a much thinner stripe. The knee crest follows the moving support from
475 to 505 without reversing. It is about one unit farther right at
rest than in the old study.

## Independent reads

Eight new five-image reviews still find the figure flat. The recurring
defects include broad hair locks, simplified face and bow, and a skirt
that hides the seat. Reported head size varies both ways with identical
heads. The first changed pixel row across all eight is 703. The expanded
128-square windows start at (800,416), (416,896) and (608,896). The
second contains only the train before washes. In the third the two ink
paths with sampled vertices are the hem trim and **A-skirt-lip-hip**,
a reflected crease running to (652,965) on the train. Do not explain
that diagonal by the apron seam. The attribution does not establish
whether the crease belongs in the drawing.

Two fresh readers saw paired crops (470,685,430,300) at 2× in order
lashdepth, bridgefold, hitchloop, hanggrain, bridgehitch, carryloop and
the reverse. Asked for shapes, occlusions and closest match without
naming the garment, both put bridgefold and carryloop first and second,
in opposite orders. Both found the old opening too deep and the released
version narrow. They disagreed about the end shape and could not identify
the layers reliably. Prefer bridgefold for the continuous facing. Two
more fresh single-image b reads, one per bridged study, inferred seating
from the spread and waist but could not locate the seat or legs. Neither
spontaneously described a supporting hand. Do not promote.

## Verification

Run `bash docs/evidence/2026-12-24-loop/review.sh` from the worktree
root. The script collects the individual commands used here. The isolated
builder has no teacher. Two checks gave identical full-resolution PNGs
per study. All eight new suites passed 11 tests each (185–233 seconds,
rounded). Knee sweep ±12, hip offsets 0 and ±8 per axis, sleeve yaw
26–36°. The six surviving studies preserve cloth over fingers and palm
over cloth. In all nine poses bridgefold's seam turns back 36–42 units
and its free fold never doubles back. This tests projection and contact,
not physical cloth simulation. compare.py verifies the changed grids
and strokes against support hashes, and the original comparison panes.
Alarm values below have no selection role.

|Study|Edge F1|Colour|PNG SHA256|
|---|---:|---:|---|
|lashdepth|0.286|45.7|dcdcf5522bbfe54f9201d653c5e38213120b6426d847ba48631a7ba6067f5524|
|freegrain|0.285|45.4|c0a9a205d7bc0dca3d7b6cbd451b3265b33de9052a6519e6737a5e2160f0a001|
|hiprest|0.288|45.7|1b85e710713e1b69bce83c60370417a29898f4570d9ea6babd8de91f1d899305|
|hanggrain|0.286|45.5|429b6c431292b2548db14d18fd02442e0ad49ed6bb933342b1dedd90b586d428|
|hangrest|0.288|45.3|fc88fb1bfc19f948f4898ad78d96a211eda7e9c0f15f9374a26b030c423ef7c2|
|carryloop|0.282|45.8|8cfe3b4e37ad5fe2918b7b6206ac7e1ba94e82961d514087609d7dbcde4bde13|
|hitchloop|0.292|45.7|5d4cb3500a6520fb2279c9b753ad3584db0d60ba7ef484765023b14faa605529|
|bridgefold|0.281|45.7|49a639684ae53e6d286e31c76949816927e138d16380980ec6582250a9792223|
|bridgehitch|0.292|45.6|348f4c40174dac17c2250c71b34c5008b4b85252876400b2f7d24d48084ece23|
