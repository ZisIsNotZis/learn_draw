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

**25 reads of 13 revisions, by 22 reader agents.** Three early readers read two revisions each, so the
count of reads is not the count of agents. This table is the whole index; `readers/` ships **fourteen**
of them verbatim (r6–r13 — j, k, l, m, n, p, q, r, t, u, x, y, z, aa; there is no `o`), and the earlier
eleven are summarised in `NOTES.md` with their quotes. **r14 and r15, the last two revisions, have one
blind read each** — both delivered, both in the reader's own `.scratch/` directory, neither part of the
count above: r14 `evidence/r14/READ.md`, r15 `evidence/r15/READ.md`.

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
| `r10` | `36b90363` | t, u | hand rebuilt as one lobed outline (its fingers had been at 0.0 px² visible); B's brace deepened; the load's wall shadow |
| `r11` | `34dad264` | x, y | three finger lobes in the silhouette; a ground shadow under each carrier |
| `r12` | `88938ca9` | z | A braces; B's knuckles move to mid-band |
| `r13` | `07fe8dfc` | aa | the palm reaches its documented width; the window sill and the rail get their values fixed |
| `r14` | `583db689` | a | the hand goes **under** the load (`hand_hook` → `hand_under`); a whole arm reaches; A's body moves behind the slab |
| `r15` | `862932ea` | b | the newel drops 8 cm and B's far-sleeve cap leaves the load's top face — the two false supports the r14 read named; no hand moves. The read put the weight on the shoulders and called it HEAVY, then found the other two rail posts still 2–3 px under the load with an illegible gap |

Two reads are missing from this table's evidence base, and they are the reason it now has a footnote:
**v and w** read a 57,423-byte PNG (`7e4a5452…`) produced by `study/try_a_brace.py` variant `a1`. That
build was never frozen and its output no longer holds the PNG, so those two reads **cannot be
re-derived from this repository** and no number of theirs is quoted as a measurement anywhere in these
documents. Both agreed the left figure was the reason they could not call the weight, which is the cue
r12 acts on — stated as their words, not as evidence.

---

## Finding 1 — nobody has ever seen a hand enclose the edge

This is the frame's single persistent failure. **Every reader who was asked the enclosure question
found it without a hint** — that is eight readers across r6–r9, not all nineteen; the earlier eleven
were asked about the material, the stair and who is where, and three of them measured the grip anyway.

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
**The test this document used to publish was wrong, and the error is instructive.** It asked: *in a
row through a hand, is the load's pale face visible on BOTH sides of the skin?* — reasoning that if it
is, the hand is drawn inside the pale surface with no edge under its digits. Measured on r9 that gave 14
rows at A and 6 at B, and "get both to 0" was published as the target a fix had to reach. **It cannot
work as a criterion.** The slab runs *along* the row, so pale sits on both sides of any hand anywhere on
it — gripping, resting, or merely in front. The number counts "the load extends past the hand", which is
a function of the hand's width, and it duly moved the wrong way on the better picture (r9 A 14/B 6 →
r10 A 13/B 14). An independent adversarial audit of this slice found the same thing from the other side:
the published test returned 0 on six revisions the documents themselves called grip failures.

**The test that replaced it** is `probes/edge_seen.py`. It takes the edge's position from the drawing's
own datum (`world.contour(u, +1)`, so probe and build cannot disagree) and classifies each column across
a grip into three mutually exclusive states: the edge stroke running *through* the hand (hand behind the
edge: laid on the face), the edge **cut by skin with band colour still visible outside it** (hand in front
of the edge: hooked over it — the only state that reads as holding), and no edge legible at all. Measured:

| rev | edge visible through hand | edge cut by skin (the hook) | no edge | skin above / below the edge |
|---|---|---|---|---|
| `r9` | A 3/18 · B 4/24 (17%) | A 7/18 (39%) · B 6/24 (25%) | A 8/18 · B 14/24 | A 89/61% · B 96/92% |
| `r11` | A 8/15 · B 11/22 (50%) | A 4/15 (27%) · **B 1/22 (5%)** | A 3/15 · B 10/22 | A 100/47% · B 95/50% |
| `r12` | A 8/15 · B 11/22 | A 4/15 (27%) · B 1/22 (5%) | A 3/15 · B 10/22 | A 100/47% · B 95/50% |
| `r13` | A 6/20 · B 1/24 | **A 9/20 (45%) · B 12/24 (50%)** | A 5/20 · B 11/24 | A 100/70% · B 96/92% |

Two things in that table must not be over-read. "Edge visible" rose from 17% to ~50% between r9 and
r11 and **that is not by itself progress**: a hand whose outline carries finger lobes shows the edge in
the notch between two fingers, and the notch is load, not grip. The state that matters is the hook, and
it got *worse* at B (25% → 5%). r12 leaves every one of these columns as r11 had them — its changes were
A's pose and where B's knuckles sit, neither of which is a grip-geometry change. **r13 is the first
revision to move the hook state at both grips**: A 27% → 45%, B 5% → 50%, and the "edge visible" share
falls at both, which is what a hand in *front of* an edge should do to these counts. What that is worth
is not decided here — the number says the geometry changed; only a reader says whether it reads.

- **aa (r13)** — the revision built specifically to make the hand the width its source claimed: "Left grip:
  skin lump x103–122, y244–272, lying ON the pad's near face … the pad end is hidden behind the arm, not
  behind the hand. … No knuckles face the viewer on either hand; both fists are drawn from the forearm's
  side with the thumb the only readable finger." Weakest thing: that same left grip. Sixth reader to name
  that corner, and the first to name it on a revision whose geometry passes the hook criterion at both
  hands. (One coordinate in that report is wrong — a pale patch at x≈490 — and is corrected in
  `readers/aa/EDITOR-NOTE.md`.)

**What was tried and failed, so nobody retries it blind.** Moving the grip station along the load
(`GRIP_U`) pushes the palm heel under the carrier's own coat. Lengthening the heel reach puts the mitt
outside the arm's span. Drawing the slab's edge as a crease **across** the hand was built and rejected.
And this round: shortening the fingertips so band colour would show outside them made B worse (band
visible below the hand 56% → 48%), and moving the hand's contact shadow onto the band made B worse still
(56% → 36%) — the shadow eats the band colour that proves the load continues past the hand. Both are
recorded with numbers in `haul/parts_grip.py`.

Which leaves the defect standing, and **no numeric target is now published for it**, because the one this
document used to publish was not a test. The honest statement is the qualitative one the readers keep
making, and the instrument that comes closest: the hook state at B is 1 column in 22.

---

## Finding 2 — the posture moved; the verdict did not

- j (r6): "The image does not say heavy." k (r6): no wrap, no tension, feet flat.
- l (r7): "nothing reads as heavy … the object appears to float." m (r7): "It reads light. The only
  weight cue is the slab's length, and no body in the frame pays for that length."
- n (r8): "it reads as light-to-moderate. The sag does the work the pose should do; the bodies are
  neutral." — with "no figure leans or throws a hip out … the right figure's knees are barely bent;
  feet are flat and unmoved" as the measurement behind it. p (r8): "It reads light … no knee bend,
  no forward counter-lean, no dropped shoulder."
- z (r12): HEAVY 0.55, and the two grips are *asymmetric*: the upper hand does straddle the end cap
  (object visible above and below it), the lower one has no object pixel outside its own footprint, so
  "the picture does not prove the load is carried rather than mime-posed". Also names the same two grey
  rectangles the sill fix removes.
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
pixels enforces that reading, and after twelve revisions nothing does — both r11 readers named the
object differently again ("padded upholstered thing", "hollow shell-like board").

---

## Finding 4 — the read that is *settled*

Not everything is contested. These were named unprompted in report after report across the rounds — I am
not claiming a tally of all nineteen reads, only that no reader disputed them and several wrote them
down as the frame's stated content:

1. Two people, one of them higher than the other, on a stepped structure.
2. One long pale object between them, not two.
3. It is being moved down, not up — from the level difference and the direction both bodies face. This
   is the softest of the four: it is a reading of the level change, not something the frame draws (no
   swing, no footfall, no wet footprint), so a reader who wanted to could argue the figures are climbing.
4. The pale mass is one continuous solid with thickness, not a flat sheet (after r4's side band).

The action is established. The **handling** is not. That distinction is the deliverable: a frame may
be legible as an event and still fail at the one contact that makes the event physical.

---

## What I would do next, and what I would not
## What the next round did, and what it cost to learn

This section used to end with a numeric target: run `probes/enclosure_test.py` on the next revision and
the count must reach 0 at both hands. **That instruction has been withdrawn**, because the test it named
cannot answer the question and returned 0 on revisions the documents themselves called grip failures.
The round that followed did four things, and three of them were wrong:

1. **Put the edge under the digits.** Tried twice. r10 rebuilt the hand as one lobed outline with a
   narrowing wrist; r11 moved the lobes into the silhouette. Both are measurable improvements in
   *geometry* — the hand now straddles the drawn contour, `build-haul.py` refuses to write a report
   otherwise — and neither made a reader see a grip. The hook state at B is 1 column in 22.
2. **Shorten the fingertips so band colour shows outside them.** Built, measured, **worse** (B's
   band-below-hand 56% → 48%). The palm sits 5.40 cm up the face, so the band shows under the hand
   whatever the tips do.
3. **Move the hand's contact shadow onto the band.** Built, measured, **worse** (56% → 36%) — the shadow
   eats the same band colour that proves the load continues past the hand. It had also, for ten
   revisions, been drawn entirely *off* the load: it spanned 4.37–5.37 cm against a band ending at 4.23.
4. **Give A a forearm and a brace.** The forearm is still not drawn (A's hand is a mitt meeting the cuff,
   which is the defect reader r named). The **brace shipped**: A's trunk lean is −8.5° where it had been
   −0.5° in every revision from r6 to r11, with the hand unmoved.

So the useful lesson is not that the grip was fixed. It is that **the two cues this document used to
recommend were both measured and both failed**, and that the frame's persistent failure has now survived
four attempts to fix it by geometry. Its price: r12 does not improve the grip at all.

Then r13 found the outline had never been the width its own source documents, and widened it: the hook
state at both grips is now the largest of the three states. **The read did not move.** aa, cold, on r13:
"neither hand grips", left grip weakest, both fists drawn from the forearm's side. Eight revisions of
moving, resizing and reshaping the same hand changed a number and not a sentence. The next lever is not
the hand's size or position — it is the join: neither hand has a wrist drawn into its cuff, so both read
as belonging to the load rather than to the people holding it.

**Would also:** give A a forearm. r (r9), and no one before him: the sleeve's outer edge is a straight
vertical at x≈93–97 and the hand begins at x≈101 with **background (93,98,92) directly beneath it** —
verified at (110,279). Nothing draws the wrist into the cuff, so the hand reads as belonging to the
load rather than to the figure. r10 and r11 each changed the hand's outline without answering this, and
A's hand still meets its cuff as one mass. It remains the cheapest unspent improvement.

**Would not:** move either hand again. Ten revisions have moved them and the reading has not changed —
the hands have been on the face, the edge, and straddling it, and no reader has yet called either one a
grip. What is left is A's missing wrist and B's cuff/hand join, which are *joins*, not positions.

---

## Provenance

Reader directories (each holds the staged PNG, its crops and `READ*.md` in the reader's own `.scratch/`
directory; **only `READ*.md` is copied into this slice — neither the PNG nor the crops are shipped**, so a
report's coordinates can be checked against the revision PNG in `evidence/`, not against the exact file
the reader magnified):
`.scratch/3369-reader-{j,k,l,m,n,p,q,r,t,u,x,y,z,aa}` (all fourteen are copied into `readers/` beside this file;
t, u, x, y, z and aa are the ones that read a frozen revision other than r6–r9).
The PNG each one read is hashed at the top of its report and **matches** the `evidence/rN/artwork.png` of
the revision in the table above — verified byte-for-byte for x and y against r11, and for t and u
against r10, which is why r10 was frozen retroactively. The exceptions are v and w, whose PNG was never
frozen; that is stated in the table's footnote above and is the only place in these documents where a
reader's evidence cannot be re-derived. No reader opened this file, or any other prose.
