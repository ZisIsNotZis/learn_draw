# Two boundaries, one opening · 26 December 2026

Cross a later descent of the background swell with a narrower rear lock
swinging outward. [Liftrim](../2026-12-26-stream/README.md) is unchanged.
Arm ends at x918.3 on row 640. The teacher has 45 uninterrupted mint samples
at x922–966. The crest moves from x943.7 to 966.7 and the lock from
928.8–961.8 to 976.5–986.3. Runs below exclude lengths under three.

|plate|intervention|mint runs|edge F1|colour|native SHA256 prefix|
|---|---|---|---:|---:|---|
|1302 liftrim|neither|5|.344|33.8|e44961f68ecc|
|1311 broadbank|field|5+3|.344|33.6|048ddde5977c|
|1312 windward|hair|5+15|.347|34.0|b1630a556404|
|1313 openair|both|5+37|.348|33.5|7f1b869f171d|

Joint release exposes more mint than the two separate gains predict.
It still splits the opening. At y735 the outer strand now falls beyond
the frame (x1035–1039), leaving blue at 968–989 where the teacher has
951–999 and 1006–1023. Do not adopt the combination.

## Native reads and calibration

Individual checks flagged fringe over the eye and a stiff pose on 1311,
a straight lower strand and low framing on 1312, an upright pose and
heavy hair on 1313. Two fresh readers compared 1311/1302/1313/1312 and
the reverse. First weakly preferred 1311 and 1302, citing a detached-looking
pink shape interrupting the lap and angular hand. Second tied all four,
citing relative head size and compact articulation. Both missed flat cel
treatment despite recognising the blue, mint, pink and ivory palette.
All scoring readers located RGB 127/204/191 and x717 at both tolerances.

[Item observations](checklists.txt) give **4 / 4.5 / 5 / 3.5 / 4.5 / 4**
for every plate. Reader A withdrew a blank-face penalty on clarification.
Four D items give 3 even though the reader reported 4. Reader B awarded
C5 vs C3. The disputed object around x220–560 below y620 is the camera
light A-rose-stream. A pink shard also crosses the teacher lap. Third
reader saw it as an overlay and verified neck, belt and shoulder continuity
on all four (C5). The neck occupies x690–762, y344–465. The chest panels
end by y700 and the front skirt starts around y707. Distinguish that gap
from the actual hand at x794–863, y834–878. The E6 disagreement stands.

1320 is a calibration control only. Decoding the teacher into PNG gave
identical RGB arrays. Both independent readers called hands hard to read,
one at the chest and one at the lap. Both reported D4 for 11110, which
actually scores **3**. No change to the gate. A complaint can survive
exact replication. Require intentional finger grouping and clear contact
without enlarging the hand or moving it to the blouse.

## Decision and cost

Six studies from temple through stream made 23 new plates in a commit
interval of 69m50s from glint to stream (elapsed, not compute). Three
more here. Published whole reads for 1254, 1256, 1261, 1273, 1281,
1293 and 1302 put D at 3.5/3/3/3/4/3/3 and F at 4.5/3.5/3.5/3.5/3.5/3/3.5.
These are different panels. Even unchanged 1302 moved half a point on D
and F and a full point on C. No reliable whole gain from these hair changes.

Run extent.py on the liftrim artwork.svg for opaque path bounds before
ink and lights. The index projects to y902 but ends visibly at 888,
the middle to 909 but ends at 897, while the little finger survives
to 900. The skirt takes the long fingertips first. Test an arch that
follows the local drape in depth, preserving a turn behind the edge.
Earlier [palm](../2026-12-25-palm/README.md) foreshortening alone leaves
that contact law intact. Assess together with gaze, fringe and separation
of the foreground light from the seated mass. Avoid changing skull scale
on testimony alone (see [headframe](../2026-12-25-headframe/README.md)).

## Replay

From root run `bash docs/evidence/2026-12-26-air/replay.sh /tmp/new-air`
with a fresh destination. Pipe checklists.txt to scripts/portrait_scores.py
using the project Python. Three isolated rebuilds matched SVG bytes and
reports after path headers. Each passed 11 tests (251, 249, 245 seconds
in table order), plus 44 pose checks across four plates and eight wind
perturbations. Optional similarity unavailable (torch and open_clip absent).
No baseline change or user presentation.

A barycentric query at each terminal section midpoint (contact.py)
confirms A-skirt-teal in front of digits 1–3 by .03246, .03159 and
.03084 depth units. No opaque competitor under digit 4. Identical
through turns 26–36 because the hip support stays fixed. This is one
contact configuration, not eleven independent demonstrations of transfer.
A covered tip alone proves neither penetration nor loss of contact.
