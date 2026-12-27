# Acting through a seated pose · 27 December 2026

Three successive panels could not separate facial variants reliably.
Test a larger contrast and a matched copy. 43 reuses [bearing](../2026-12-27-bearing/README.md)
32. 61 is a guarded down-left glance. 18 recognises someone with
an open smile. The last two differ in one performance parameter.
Keep the skull, seated supports, clothes, lighting and grip design.
Both retire the extra vertical shirt strokes and restore the
narrower fringe openings of brace.

## Predictions before reading

* Without the teacher, the first descriptions of 18 should mention
  positive engagement or a smile and 61 should be more reserved,
  attention lowered. Ask separately before showing the pair. Look
  for recognition of the same sitter. A smile alone would show
  mouth legibility, with weaker evidence of a change in attention.
* Compare 61 to 43 against the teacher. A difference between the
  extremes cannot establish fidelity, or a successful hand.
  Rate 18 against the same rubric as a hard contrast, keeping
  intended differences distinct from accidental damage.

## Construction

Let the pelvis support the turn. At recognition release part of
the rib cage excursion, counterturn the neck, lift the chin (nod
12° to 6°), change head yaw 32° to 29° and roll −2° to 4°.
Raise and round the brows, open the lids, shift the paired irises
together from the far side toward centre. The outer third of the
near lid drops more than the far one in reserve. Thin the upper
fan and hold the corners. Bow the lip seam around two corners
on the turning muzzle. The same curves make an open smile as
the corners spread. No new face components.

Run `bash docs/evidence/2026-12-27-acting/replay.sh /tmp/guarded`
and repeat with a different unused directory and second argument
`lift`. Both ends pass the ensemble suite, including the crossed
head poses, as well as 27 heel and nine index contact checks.
range.py tests nine samples including both ends for simple outlines,
containment and full visibility of the mouth, pupils and glints.
Projected mouth area increases from 12 to 210 square units.
Only the endpoints receive complete artwork checks.

| Native plate | SHA-256 | 11 tests | F1 | Colour distance |
|---|---|---:|---:|---:|
|61|b102715e77487c3a0111ac3ac9c6f0e07f3ccd2ad2e6e6ed6c0fe0a095283298|272 s|.431|27.4|
|18|2c71791c5ab320343f55a5e94f91c555176f0b376ec47fc3561873d1bd0dc673|278 s|.423|27.8|

Two isolated builds per plate, identical SVG, manifest body and
check PNG within plate. The builds ran concurrently. In native
coordinates the pupil centres go from (631,280) and (724,277) to
(636,265) and (731,272). The line between them turns from −1.8°
to +3.9°. The bow and cuff move less than two pixels. At y675
x665 belongs to the near blouse in both, with the far forearm
around x582–606. Four finger sections at y890 span x842–859.
The same two peripheral report boxes start at (896,960) and
(960,640). The third at (704,256) straddles the near eye.

## Blind descriptions

Two fresh Luna readers each saw one unlabelled draft first.
A first described 61 as seated, quiet and lost in thought, looking
down-left with pressed lips. B first saw 18 as seated or leaning,
smiling to the left, relaxed and friendly. After exchanging images,
both identified the same sitter. A cited wider eyes, lifted gaze
and the open smiling mouth in 18. B described the lowered lids
and tight mouth of 61 as almost sad. Neither saw substantial
change to the seated action. This supports a readable contrast
in affect. It does not isolate a cause, prove recognition of a
specific event, or demonstrate generalisation to a new pose.

A free reader first saw a slightly downcast seated or reclining
figure in 61. With the teacher present, the same reader reported
a frontal vacant expression, lost lower lid marks, clumped cheek
hair, blocky ribbons, a long arm and insufficient lap structure.

Two calibrated readers saw 61 and 43 in opposite orders and 18
last. Both tied 61 and 43, and found 18 clearly less like the
teacher. A saw a mitten at the shirt and faint finger divisions
at the side, B counted the side fingers. Both failed E6. A's
supposed chest hand lies on the bodice. B explicitly confirmed
C5 (same edge crossings) yes and intentional contour no. Record
observations separately from their arithmetic.

B and D differed by two. A third calibrated reader found the
nose and mouth readable but could not separate the fingers, read
a hand at the shirt and judged the head large. All three readers
located the upper-right sitter, lower shard and mint tip x717 at
both tolerances before scoring. The third initially measured the
sample row only and corrected to all rows before seeing drafts.

Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-27-acting/checklists.txt`.
All three plates score **3.5 / 3 / 3.5 / 3 / 4 / 3.5**. The identical
control image 43 received higher scores from the previous panel.
Do not attribute this shift to geometry. The D expression bonus
needs all five features and the target expression. A visible smile
can change the whole read without moving any checklist item.
Neither a pass nor a new best. Preserve 61 and 18 as an acting
pair. The next contrast needs an actual change of contact and
support, with forearm, hand and garment responding together.
