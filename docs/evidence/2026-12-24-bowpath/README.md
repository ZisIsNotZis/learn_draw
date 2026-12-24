# Which part of the bow turns?

A four-way structure study, leaving ink and colour alone. Keep **tailwind**
for the next line study and **dressed** as control. Neither is accepted.
The two readers could already follow both tails in the control.

## A narrow turn can still be continuous

The old long tail changes winding at row 12. Its two ends project only
0.6 units apart normal to the local centreline, yet all five vertices
are exposed. Neighbouring rows cover the same station. To measure that
material, take the chord joining the middle vertices one section either
side, centre on the midpoint of the two edges and slice the triangles
perpendicular to the chord. Merge overlapping spans before adding widths.
Every slice in this study has one span. This measures the projection
before ink and external occlusion. It cannot certify perceived continuity.

| study | path | cross section | long / short width | exposed reverse area, long / short | F1 / distance | PNG SHA256 prefix |
|---|---|---|---|---|---|---|
| dressed | old | flat | 5.53 / 10.26 | 2169 / 1117 | .301 / 43.5 | 585ff672d0a7 |
| tailwind | swept | flat | 5.52 / 8.33 | 2438 / 2325 | .308 / 42.9 | 6d076ab28ed5 |
| edgecurl | old | arched | 16.13 / 20.90 | 2169 / 1645 | .301 / 43.5 | 6bf6a4270af4 |
| windcurl | swept | arched | 15.88 / 19.57 | 2438 / 2966 | .308 / 42.9 | 8bb50c2761c2 |

Widths are sampled minima within ±20 drawing units at 0.1 spacing.
Repeating at unit spacing changes them by at most 0.11. The last three
short minima lie at the window boundary, so they only describe that
neighbourhood. Areas sum depth-visible triangles before outlines.
The last two diagnostics are breakage alarms and identity checks.

## Evidence for the longer path

A teacher-only connected colour check at three RGB tolerances finds the
long blue fork reaching x425–426 and the descending blue fork reaching
y681–683. The latter covers about 1900–2040 pixels inside the outline.
A seed above the turn at (567,605) samples background. The retained seed
(582,640) sits inside the blue fork. These counts exclude dark boundaries
and cannot be directly equated to uninked triangle areas.

The old descending fork ends at (633,635) and (616,615), high and to
the right. Letting the loose end trail past the cuff puts the corners at
(561,674) and (544,654). The long crest rises from (547,565) to
(538,541), with the outer corner moving from (443,615) to (430,602).
The tied grid hash stays 62797cb09d11 in all four. Depth changes the
visible reverse of the centre slightly as the tail crosses it.
Arching both turns adds short blue facing even though neither fork moves.
There is no independent preference for this extra volume.

## What readers could see

Three fresh whole-bundle reviews still found broad hair, flat skirt
panels and simplified clothing. One saw angular tails. The three
64-square regions start at (448,960), (960,576), (640,960).
The enlarged windows cover teal skirt, hair over arm and cuff, and
skirt over underskirt respectively. None samples the bow.

Two more readers saw the same four chest pairs in opposite orders.
Both followed a left and a descending tail. One preferred dressed
because the teacher seemed to show only a short blue end behind a hand.
The visible fork contradicts that location. The other grouped the swept
paths first and could not distinguish their turns. This leaves an open
question about how the facing emerges. Neither ranking proves a win.

All four gathering strokes survive depth clipping. On the left they
reach (685,492) and (683,513) beside the cinch, still widely separated.
The teacher gathers into a narrower pinch with a returning lower fold.
Test convergence independently of closing the two uninked fork edges.
Keep the collar fixed and check whether the descending turn reads across
the cuff before changing any dye.

## Replay

Run `bash docs/evidence/2026-12-24-bowpath/review.sh` from the repository
root. The reference stays outside each build. The three new studies
passed 11 tests each (196–198 seconds each), paired renders matched,
and the upper-body crossing audit passed at turns 26 through 36.
The ribbon check now compares the two returned hair outlines separately
when the temple exists. The old single-outline comparison failed even
on the control. The original single-outline branch remains available.
The local pairs were verified against both source crops at nearest 2×.

## Do the lines explain the knot?

Hold tailwind fixed. A pull starts at the centre of each returning
wing's throat and fans toward the old outer endpoints. Split at every
row, column and diagonal in material space. At three scales the ribbon
proof checks that both ends of each segment belong to one triangle of
that wing. Separately, connect the two selvedges at each notched cut.
The cloth itself determines visibility in both experiments.

| version | pull | cuts | F1 / distance | PNG SHA256 prefix |
|---|---|---|---|---|
| tailwind | no | no | .308 / 42.9 | 6d076ab28ed5 |
| forkink | no | yes | .309 / 42.9 | 3d115f0d3918 |
| pleatpull | yes | no | .308 / 42.9 | d495a898c573 |
| pleatink | yes | yes | .309 / 42.9 | 318162479d38 |

Of 231 original paths only four changed. Two cut paths were added.
Canonical SVG after removing those six IDs is identical. The left
visible pair formerly ended at (685,492) and (683,513), now at
(684,498) and (682,506). The right separation drops from about 26
to 10. The shared roots hide under the wrap. Both cut lines survive
from corner to corner. The three check regions have the same coordinates
and owners as in the path study.

Three new whole-frame readers still saw broad hair, simplified arms
and lost skirt layering. The reported raised arm in the first region
cannot be located there. It contains only skirt under the foreground.
Two local readers saw the four pairs in opposite orders. Both described
a regular centre with long rays where the original has shorter asymmetric
creases. Neither could choose a better pinch or a convincing turn over
the cuff. One saw more jagged ends in pleatink than forkink, yet both
tip crops match byte for byte between those two. The knot crops also
match across the two cut treatments for each pull setting. See ink.py.

Keep tailwind for the next whole study. Archive these line treatments.
A smaller visible gap alone does not establish compression. Reopen
the bow when the wrap itself can bend asymmetrically. No promotion.

Each of the three line studies passed 11 tests (190–195 seconds) and
two identical check renders. The replay script includes both studies.
