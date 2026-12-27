# Where is the sitter supported?

[Seat](../2026-12-27-seat/README.md) raised a question about the lap.
Before changing it, test how much anatomy readers can recover from
the teacher alone. Reuse [Fan](../2026-12-27-fan/README.md) 27.
No new render, score or promotion. Existing alerts .433 / 27.4.

Four fresh Luna readers saw one native image each without labels or
rubric. 19 was the JPEG teacher, 63 the PNG control. Same questions
within each language. First ask action, support, knee and hand locations
and uncertainty. Only then ask for cuff paths, panel and hand crossings
and ownership at (665,650). Responses condensed below.

| reader | first read | after tracing |
|---|---|---|
| A · Chinese 19 | seated, slight recline, fabric supports, left foreground knees uncertain, neither hand clear | central hand, suspected sleeve at 667,611, possible waist overlap |
| B · Chinese 63 | seated or cross-legged, lower left and centre knees uncertain, lower right hand visible | cloth at centre, near crossing uncertain |
| C · English 19 | seated, slight recline on soft blue mass, knees 760,820 and 180,875 uncertain, possible brace | central glove over waist, no clear panel crossing |
| D · English 63 | seated, slight forward lean on dark support, knee 405,805 and possibly 790,805, near hand rests | central hand and panel overlap |

All saw sitting. No agreement on the support even within 19. Both
teacher readers inferred a central hand after prompting. This cannot
establish its identity. The point itself is blue-grey RGB 108/143/163.
On 63 it is the near blouse fall, with the far arm ending at x611 on
that row. At y690 the fall interrupts the belt from x658 to 688.
At y720 the belt interrupts the skirt from x644 to 738. These are
different boundaries. Preserve the existing rubric and misses.
Do not require precise hidden knee locations as evidence of likeness.
The small prompted sample cannot overturn spontaneous floating reads.

## A visible difference at the loaded edge

Run `.venv/bin/python -B docs/evidence/2026-12-27-support/contact.py DIR`
with DIR the fan directory produced by Fan replay. Native half-open
runs exclude isolated pixels. Pale green and rose are separated because
the small pink shape at the wrist otherwise extends the apparent hand.
Colours alone identify neither material nor depth.

| row | teacher navy ends | first light | Fan navy ends | first light |
|---|---:|---|---:|---|
|880|830|831–848|836|842–860|
|890|838|839–850|842|843–847|
|895|842|843–850|846|857–861|
|900|846|846–851|849|860–863|
|905|849|850–852|852|862–865|

Fan's SVG resolves the ambiguity. The thumb meets the train at y875.
At 880 the bank ends at 835.4 and the index starts at 842.1.
At 890 they meet at 842.0. At 895 the index has gone behind the
cloth and the middle finger starts 11.6 px beyond the bank. At 900
the gap is 11.3 px. A real shared knot can still look like a hand
floating off the fabric. The teacher light tapers alongside the bank
through 905. Its exact finger assignment remains unknown.

Test a longer bearing surface from palm through proximal index before
the curl, retaining independent free fingertips. Compare with Fan for
action, finger legibility, lap volume and whole likeness. Check the
surface over hip changes for penetration and lost contact. Do not
move the knee or hide fingers simply to erase a colour gap.
