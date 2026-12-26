# Where the blue ends · 26 December 2026

Does the skirt start too late, or does the background follow it too far?
Keep the original forelock from [the eye study](../2026-12-26-temple/README.md),
hip and wrist fixed. Return the blue current beneath its incoming arc using
the far support and knee spacing. Independently open the outer sweep of
the three fabrics over that support. The added displacement is quadratic
in sine so the tangent at entry stays put. Depth resolves the cloth.

| neutral ID | build | first blue run at x60 | edge F1 | colour distance | native SHA256 prefix |
|---|---|---|---:|---:|---|
|1254|veillash (reused)|728–833|.338|34.5|042d8b97a934|
|1261|lipbank|728–760|.338|34.1|b0f8c45a8758|
|1262|widefold|728–811|.347|34.6|96a69846db38|
|1263|widebank|728–760|.347|34.3|d7e79461e027|

The teacher's run is 738–763. At x25/60/100 the lower edge ends at
753/763/769 in the teacher and 753/760/766 in both curled versions.
At x5 the teacher has no such run and the curl still has one at 731–749.
The original bank itself extends to y1100.6 at all five stations.
The earlier end after spreading alone comes from covering blue with cloth.
The curl changes only A-field-bank and first affects the picture at y749.
The sweep affects cloth as far as x712 from y756. No upper pose changed.

## Review

Three separate five-image reads all found simplified hair overlaps.
Both curled versions drew comments about a smaller, more upright figure.
Their report squares start at (896,512), (960,640), (960,704), on the
right sleeve, cuff, arm and hair. The sweep-only reader's “shoulder”
in the first square (0,768) is the field and skirt. Its other squares
start at (896,512) and (960,704). No shoulder edit follows from that hint.

Opposite orders on (0,610,375,390) put all three changes together ahead
of the control in one read and both curls together first in the other.
Both missed the succession of small folds and pale blue cloth below.
In whole comparisons one chose the sweep alone and one tied all four.
Use the curl alone for grading as the smaller shared local preference.
There is no reliable whole-pose winner.

## Reproduction

From the root run `bash docs/evidence/2026-12-26-bank/replay.sh /tmp/bank-fresh`
with a new directory. The original run reused 1254. Each new build runs
without the reference, checks twice externally and compares native PNGs.
At each of 25 far support offsets (both axes −8 to 8 by 4) for control
and combined, the bank triangulated and the lower assembly probe found
no intersections involving the three fabrics among 12,410 triangles.
This samples the extremes of the design comparison, not every pose.

All three suites passed 11 tests apiece (222–223 seconds per suite).
An independent reference-free rebuild of lipbank matched SVG bytes
and the build report after its first two path lines.

## Whole reading of 1261

Both primary readers identified the seated figure at right, head high,
pink lap shard and RGB (127,204,191) at (100,420), component right edge
717 at both tolerances. Counts and anchors in A–F order:

| reader | counts | scores |
|---|---|---|
|1|4/4 5/6 5/5 2/5 5/6 4/6|4 4 5 1 4 3|
|2|4/4 5/6 5/5 4/5 5/6 5/6|4 4 4 3 4 4|

Reader 1 initially assigned D3 to three items (anchor 2), then withdrew
eye alignment on clarification and retained only eye layers and hat.
Reader 2 also credits alignment and the hand. Both miss the small facial
marks. They disagree about proportion versus a second arm and about
the background wave. Both miss the hand crossing the skirt, despite
the palm interruption measured on the unchanged control. One wants
the torso and hand junction clarified, the other a more layered lap
under the shard. Test the cloth turn through that junction.

A fresh D-only reader verified the same target facts, counted all five
items and gave 4 (expression too neutral). D median 3, spread 1–4:
feature visibility remains reader-dependent. Recorded vector for 1261
is **4 / 4 / 4.5 / 3 / 4 / 3.5**. Gate open, baseline unchanged.
