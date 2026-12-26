# Where does the arm disappear? · 26 December 2026

Four views of one [drape](../2026-12-26-drape/README.md) construction.
Remove the entire tied strip after anchoring the collar and before
visibility. Independently remove all five foreground light streams.
Keep hair, field, sleeves, hand, lap and camera unchanged. The missing
bow and lights deliberately break the imitation. These are diagnostic
views, ineligible for baseline or for a six-axis acceptance vote.

|Blind ID|Bow|Lights|Visible far sleeve + cuff + arm|Empty rows|F1|Colour|Native SHA256 prefix|
|---|---|---|---:|---|---:|---:|---|
|56 reused|yes|yes|5640|541–564|.347|33.2|23d2a64b965a|
|29|yes|no|5640|541–564|.336|42.8|49069d4b0ec5|
|41|no|yes|12423|none|.339|35.1|1be8683f9575|
|73|no|no|12423|none|.329|44.8|ea7e040c7e7b|

## Two different interruptions

Sample the union of opaque intervals halfway through each row.
Area is approximate in squared canvas units, before ink. Each pair
with fixed bow agrees on every row. No sampled far arm interval
intersects a foreground light. Indirect effects on grouping remain
possible. A nonempty row need not connect to the next one.

At the upper break, the long tail crosses the shoulder mass and
the falling end emerges from the knot. Farther down at row 605,
the width falls from 32.1 to 0.7. Relabel the strip's triangles
by material interval without changing depth, resolve the bow against
itself and intersect the resulting intervals with the bare chain.
Overlap sums to 6782.9, accounting for the visible loss. Of this,
2890.6 belongs to the returning left wing, 899.3 to the long tail,
1184.1 to the initial fall and 1552.7 to the turned blue end.
Moving just the blue end cannot open the upper break. The teacher
also interrupts the far arm, so an unbroken contour alone is a
poor design requirement.

## Review

Fresh readers first described the native images, then saw the rest
of their check bundles. 73 elicited a bent second arm but also a
phantom pale shaft. 41 elicited only the near arm. 29 elicited a
hidden arm. The prior 56 reader could not follow the far arm. After
comparison, readers consistently described an oversimplified lower
mass but disagreed on lean. For 73 and 29 the three detail windows
start at (448,960), (832,960), (320,896), all in the missing light
streams. They do not establish exposed skin. For 41 they start at
(640,512), (896,512), (960,704), covering the removed tie and right
hair/arm. Do not use those windows to locate the far wrist.

Prompted native comparison after first reads, orders 73/56/41/29
and 29/41/56/73. A traced two forms in all four but turned the far
arm inward to the waist. Its centre actually runs from (592,597)
through (589,641) to (549,776), away from the waist. B traced one
arm confidently on all four and lost the other behind the skirt.
Both inferred seated weight from the lower mass without a distinct
contact. Neither ranked action. Small panel, repeated views, no
evidence of equivalence. The geometric gain failed to produce a
clear advantage even with the entire obstruction removed.

The teacher has a bounded teal patch between near elbow and waist.
At y700 the drape belt ends around x754, train x755 and arm begins
at x863. The [sash comparison](../2026-12-24-sash/README.md)
already tested foreground ownership of this space against the
similarly coloured field bank. Its function remains uncertain.
Do not infer an armrest or hand support from colour.

**Decision.** Retain the bow. Stop opening the arm window in
isolation. The far elbow changes direction very little and the
wrist terminates behind the lap. Test the coupled pose instead.
Define the hidden contact and load path first. Compare a relaxed
hanging reach with a braced reach on the same seated support,
requiring the elbow, wrist and loaded folds to change together.
A reader should distinguish the actions without labels. A hidden
wrist does not need a fabricated visible hand.

## Reproduce

From the worktree root use the drape replay to stage /tmp/drape.
Use an unused path for /tmp/unpin.

```bash
l=docs/evidence/2026-12-26-unpin
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
bash "$l/run.sh" /tmp/drape /tmp/unpin
.venv/bin/python -B "$l/sections.py" /tmp/drape/$p/artwork.svg /tmp/unpin/{plain,light,tie}.svg
PYTHONPATH=/tmp/drape/$p:/tmp/drape .venv/bin/python -B "$l/owners.py" /tmp/unpin/plain.svg
```
