# Reading the iris through the lash · 26 December 2026

68 reuses [facing 82](../2026-12-26-facing/README.md). Preserve
the short shirt, lap, fingers and the turned head of pivot.
[Nape](../2026-12-26-nape/README.md) raised the face but moved
the far pupil across the temple. [Vault](../2026-12-26-vault/README.md)
changed the lid opening and the drop of the gaze together.

32 extends the neck above the collar by .08 head radii before
swinging it on the existing arc. This carries the whole face up
6.5 at working balance. Projected pupils (632,280) and (727,277),
nose (661,319), mouth (678,352), chin (690,377).

95 keeps these landmarks. Bring the iris equator closer to the
pupil in proportion to head turn. Replace the squared central
lid closure with a shallower arch and ease the near temple drop.
Move lash pressure outward. The two fringe ends separate and
taper above the opening. Retain cheek, gaze excursion and glint
positions. This tests the group as one framing decision.

## Geometry

Use `bash docs/evidence/2026-12-26-arc/replay.sh /tmp/arc-new`
from the root with a new directory. With each isolated source
directory and its root on PYTHONPATH run arc/axis.py, nape/marks.py,
vault/action.py and nape/frame.py (pass the facing bound figure.py
to frame.py). Run gesture/pose.sh on each build directory.
These probe names abbreviate the dated 2026-12-26 directories.

At three balances the face follows the skull and the arm, hand,
bodice, far arm and apron grids remain unchanged. Both pass the
27 neck, brim and independent lid/gaze combinations, plus the
nine turn/roll views for pigment exposure, reflection and lid
support. The visible pigment centroid includes the reflection,
pupil and both iris fills before ink. Positive is screen right.

| measure | 68 | 32 | 95 |
| --- | ---: | ---: | ---: |
| far centroid from pupil | 4.34 | 4.34 | 2.76 |
| near centroid from pupil | 8.97 | 8.97 | 6.07 |
| far lash lower edge at pupil | 264.4 | 257.9 | 255.9 |
| near lash lower edge at pupil | 258.9 | 252.4 | 251.0 |

The centre of visible colour moves left relative to the pupil.
This is not a measurement of perceived gaze.

Both isolated builds reproduced the SVG, normalised reports
and native PNGs and passed the pane checks. The changed native
RGB bounds are x424–1023 y13–760 for 68 to 32, including the
hat and long locks. For 32 to 95 they are x617–769 y185–300.
Both sets of detail panes show the same shoulder (800,416),
cuff (896,608) and forearm (896,672) under the long locks.
The changed expression is judged on the full image.

| plate | tests | edge F1 | colour distance | native SHA prefix |
| --- | --- | --- | --- | --- |
| 68 | reused | .342 | 33.2 | 32823aabca54 |
| 32 | 11 in 212 s | .337 | 33.7 | 441862d80c4c |
| 95 | 11 in 207 s | .336 | 33.7 | 4fbc4b4c0b0b |

## Whole review

All three scoring readers returned 127/204/191, x717 twice,
the seated figure at right and lower coral shard. Both primary
readers saw mint, navy, cream, rose and cyan. Both scored 95
alone before seeing 32/68 and 68/32 respectively. A preferred
95 slightly. B saw a marginally lower gaze on 68 but no winner.
Neither identified the intended downcast expression. A read
the shirt at x650–700 y630–700 as a hand. The far arm ends by
x615. B located the near fingers around (845,885). A reported
fewer highlights in 32. The two glints retain their shapes and
areas, and move with the skull.

First looks on 95 and 32 both saw quiet attention toward the
left, one pensive and one distant. Neither reported downward
attention. Both described a hanging arm. One called the eyes
wide, the other small. Both found the forked locks missing at
the cuff. Two sheets do exist there. A split in the geometry
does not establish that the pointed crossing survives in ink.

A and B differed by two on both D and F on every plate.
Recount with `.venv/bin/python scripts/portrait_scores.py <docs/evidence/2026-12-26-arc/checklists.txt`.

The third reader saw the mint sweep, curls and lap detail on
all three. They located the new nose and mouth near (660,321)
and (678,352), but also mistook the shirt for a hand. They
accepted the size and alignment on 68 only. No expression bonus.
Median resolution gives 68 **4/4.5/5/4/4.5/5**, both children
**4/4.5/5/3/4.5/5**. Identical input 68 scored D3.5 last round.
The sporadic crossing of the score threshold cannot resolve
the reported structural and expressive failures. No promotion.

Retain the previous head. The controlled comparison gives no
basis for another small adjustment to pigment position. Study
the visible fork around the shoulder and the broad silhouette
of the turn, including the space between cheek and shoulder.
Check the actual inked boundaries. Do not assume widening the
gap between two existing strips creates a fork.
