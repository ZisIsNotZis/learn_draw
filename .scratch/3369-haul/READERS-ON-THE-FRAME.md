# What blind readers saw, revision by revision

Every reader below was given **one PNG and nothing else** — no source, no notes, no other revision, no
statement of what the picture was meant to show. They wrote their own report in their own directory,
marked each line FACT (measured) or GUESS, and cut their own magnified crops. That constraint is the
whole value of the instrument: the author cannot see his own frame.

The point of collecting them here is not a score. It is that **the same two defects were found
independently, in different words, in four consecutive rounds** — and that the frame's changing
posture did and did not move them.

---

## The rounds

**19 reads of 9 revisions, by 16 reader agents.** Three early readers read two revisions each, so the
count of reads is not the count of agents. This table is the whole index; `readers/` ships the last
eight verbatim, and the earlier eleven are summarised in `NOTES.md` with their quotes.

| revision | PNG sha256 (first 8) | readers | what the round was for |
|---|---|---|---|
| `r0` | `c7738894` | a, b, c | first build |
| `r1` | `54f2e880` | d, e, f | answered r0's reads: far hands dropped, collars reseated, sleeve leak fixed |
| `r2` | `268b6967` | g | `tube.limb()` — the sleeve stopped being a cape |
| `r3` | `fe43001e` | h | knee joints, sag, pinched/bulged load |
| `r4` | `7a50d680` | b, c, g | side band → thickness (b and c re-read; g read r2 before) |
| `r5` | `9aed4261` | *none* | the landing's mass — the answer to r4's reads, never read itself |
| `r6` | `397ea372` | j, k | grip rewritten as one hook; arms solved to the solved wrist |
| `r7` | `b3ab5908` | l, m | hand datums from `world.contour()`; droop windowed between the grips |
| `r8` | `f8af0c65` | n, p | `TIP_BANDS` 1.55 → 1.02 — no fingertip over bare background |
| `r9` | `006b8845` | q, r | `SAG` 12 → 15 cm; B's hip 8 cm toward the load |

There is no `r10`, and no reader has ever seen a revision that is not in this table.

---

## Finding 1 — nobody has ever seen a hand enclose the edge

This is the frame's single persistent failure, and every reader found it without a hint.

- **j (r6):** "split, and neither side grips … the hands are laid-on/behind, not gripping, on both
  sides."
- **k (r6):** "Both hands are drawn entirely BELOW the board's lower silhouette; neither covers a
  single pale face pixel … the grip is implied by adjacency, not wrap-around."
- **l (r7):** "neither hand shows any part of the object between two digits … as shapes they read as
  hands lying on top of a board."
- **m (r7):** "Palm pressed on the top face near the rounded end; resting, not gripping. No thumb under
  the rim, no fingers on the far side."
- **n (r8):** "Because the hands only abut instead of wrapping, the slab reads as passing behind the
  hands or being pushed flat, and the picture loses its whole premise — two people sharing a heavy
  load — at the only two places that could prove it."
- **p (r8):** "No part of the object is visible between any two digits on either hand. Checked row by
  row over both hand regions: **0 rows** have object pixels enclosed by skin on both sides."
- **q (r9):** "Object between digits: **ZERO.** … No hand closes on anything. Left hand: fingers
  overlap the object's edge but stop on top of it … This is the worst failure in the frame."
- **r (r9):** "Neither hand has an arm" — and, the sharpest of the eight — "the hand is drawn **inside**
  the painted surface, not gripping an edge." That sentence turned out to be the correct diagnosis
  and the others were symptoms.

These eight readers, four revisions, one sentence each. This is not a disagreement about taste; it is a
measurement all eight reproduced. The one thing they do not agree on is *why*: for q, l and m the hand
is beside the edge; for p and r, above and below it. Both can be true at once, and the pixels at A say
they are — a thumb above, fingers below, and no pressure between.

**What the eleven earlier reads do and do not add.** They were asked different questions — the object's
material, the stair, who is where — and their grip remarks are not uniform: h (r3) measured it hardest
("one grip is over the face, the other under the edge; neither closes round anything"), b (r4) found
the right hand overlapping the slab in only **3 columns**, c (r4) found the band instead of the grip, a
(r0) described both hands as in front of the near face and did **not** call that a failure. So the
honest statement is narrower than "nineteen readers agreed": the eight readers asked *does a hand
enclose the edge* all said no, and three of the eleven earlier ones measured the same thing without
being asked. The rest never put the question. The archive is nineteen reads; the vote is eight.

**The test they converged on, and why it was the wrong question.** Most readers of r7/r8 phrased it
as: *in any row through a hand, is a run of the object's pale face strictly between two runs of
skin?* On r9 that returns **0 at both hands**. It has never returned anything else — and it is a
false negative, because no part of the picture requires a grip to look like a horizontal pinch.

**The test that decides it is the inverse.** *In a row through a hand, is the load's pale face
visible on BOTH sides of the skin?* If it is, the hand is drawn **inside the pale surface**: there is
no edge under its digits to be gripped, only face continuing past them on both sides.

Measured on r9 with `probes/enclosure_test.py`: **14 rows at A, 6 rows at B.** At A's fullest row
(y=262) the load's own side band is at x 95–98, A's skin runs x 101–119, and the load's face resumes
at x 122 and continues to the far end. That is the defect, stated as a number, and it is what
reader p meant by "both hands are drawn entirely BELOW the board's lower silhouette" and what reader
r meant by "the hand is drawn inside the painted surface, not gripping an edge."

Three successive readings of this frame produced three different statements about the grip, and the
last one is the one supported: the hands are not beside the object (p, r disproved that) and not
pinching an edge (TEST 1 disproved that) — they are **painted over its face, with the load visible on
both sides of them.** Reader r also supplied the half of that which is a separate, cheaper defect:
"no visible pressure, no cast shadow line under either digit, and the finger wedge's tip (120,262)
simply stops in the middle of the pale surface."

**What was tried and failed, so nobody retries it blind.** Moving the grip station along the load
(`GRIP_U`) pushes the palm heel under the carrier's own coat. Lengthening the heel reach puts the mitt
outside the arm's span. The one experiment with a physical argument — drawing the slab's edge as a
crease **across** the hand, since a closed hand hides the edge it grips — was built with
`probes/r9try.py` (a variant build; the trial PNGs are not shipped, and the script is historical — it
needs the author's `look/` tree, see `probes/README.md`) and rejected at the time on the
0-rows test. That rejection now has to be
re-examined, because the test it was judged by is the one this document has just shown to be wrong.
Re-measured with the both-sides test, on the variant's own PNG: **crease 10 rows at A and 6 at B,
against r9's 14 and 6.** It is a 4-row improvement at one hand and nothing at the other. So the
crease does not solve the defect either, and the original rejection was right for a reason nobody had
written down: the band is drawn on the *face* side, so face still shows past the fingers.

Which leaves the defect standing, with a test that can now be pointed at any future attempt: **the
number must reach 0 at both hands.** Nothing has yet come close.

---

## Finding 2 — the posture moved; the verdict did not

- j (r6): "The image does not say heavy." k (r6): no wrap, no tension, feet flat.
- l (r7): "nothing reads as heavy … the object appears to float." m (r7): "It reads light. The only
  weight cue is the slab's length, and no body in the frame pays for that length."
- n (r8): "it reads as light-to-moderate. The sag does the work the pose should do; the bodies are
  neutral." — with "no figure leans or throws a hip out … the right figure's knees are barely bent;
  feet are flat and unmoved" as the measurement behind it. p (r8): "It reads light … no knee bend,
  no forward counter-lean, no dropped shoulder."
- **q (r9):** still "Nothing in the frame says heavy" — but the measurements changed underneath the
  verdict: the right figure now has "about 16 degrees of knee flex" and a torso that "sits over the
  rear shoe". Compare p on r8: "no knee bend … no forward counter-lean".

So `B_HIP`'s 8 cm move did reach the pixels — the knee and the trunk measurably changed (the build
reports `b_trunk_lean_deg` −7.7 against −0.5 for A) — and it was not enough to change the sentence a
reader writes. That is the honest result of r9's posture change. Note also the direction of the two
rounds: on r8 the sag was the *only* thing a reader credited with weight ("the sag does the work the
pose should do"), and r9 then raised the sag too. A reader of r9 still says no. Two structural cues,
each measurably present, still do not add up to one seen one — which is evidence that the missing
thing is not a dose of either.

---

## Finding 3 — the object, still unnamedable, and now for a stated reason

- k (r6): "a board or panel blank — foam board, insulation panel, or a plain plank. I would not bet on
  the material or the trade."
- n (r8): "an upturned hull — a canoe or small boat — or a long heavy timber/bench slab."
- p (r8): "Plank, mattress and sofa cushion all read equally from the pixels."
- q (r9): "A rolled/carried mattress or canvas bedroll. I cannot name it with confidence: there is no
  strap, no seam line, no handle."

Four readers, four different objects, each naming what stopped them: no fastening, no seam that closes,
two ends that do not describe the same material. The build's own title says mattress; nothing in the
pixels enforces that reading, and after nine revisions nothing does.

---

## Finding 4 — the read that is *settled*

Not everything is contested. Every reader of every round got these without effort, and they are what
the drawing actually states:

1. Two people, one of them higher than the other, on a stepped structure.
2. One long pale object between them, not two.
3. It is being moved down, not up — from the level difference and the direction both bodies face.
4. The pale mass is one continuous solid with thickness, not a flat sheet (after r4's side band).

The action is established. The **handling** is not. That distinction is the deliverable: a frame may
be legible as an event and still fail at the one contact that makes the event physical.

---

## What I would do next, and what I would not

**Would:** put the edge *under* the digits. The measured defect is that pale face is visible on both
sides of each hand (14 rows at A, 6 at B), which is only possible because the hand is painted on the
load's flat face rather than across its silhouette. The fix is not a joint move and not a crease: it
is to make the hand cross the contour — fingertips on the darker side band, palm on the face, the
contour's own line running *between* them. That single condition is what all three tests were
circling, and it is testable: **run `probes/enclosure_test.py` on the next revision and the number
must go to 0 at both hands.** If it does not, the change did not land, whatever the crops look like.

**Would also:** give A a forearm. r (r9), and no one before him: the sleeve's outer edge is a straight
vertical at x≈93–97 and the hand begins at x≈101 with **background (93,98,92) directly beneath it** —
verified at (110,279). Nothing draws the wrist into the cuff, so the hand reads as belonging to the
load rather than to the figure. That is cheaper than the grip and may matter more at first glance,
because it is visible at 1:1 before any zoom.

**Would not:** move either hand again. Six revisions have moved them and every test result has been
identical — the hands were always on the face, never across the edge.

---

## Provenance

Reader directories (each contains the staged PNG, its crops, and `READ*.md`):
`.scratch/3369-reader-{j,k,l,m,n,p,q,r} (copies in `readers/` beside this file)`. The PNG each one read is hashed at the top of its report and
matches the `evidence/rN/artwork.png` of the revision in the table above. No reader opened this file,
or any other prose.
