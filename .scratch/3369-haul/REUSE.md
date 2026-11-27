# REUSE — what the doorway method actually saved here, measured

The doorway slice (`#3284`, `.scratch/3284-newcomer/attempt-c-chair/`) ended with a `FRICTION.md`
listing what its method did and did not carry. This slice was commissioned to **test those claims on a
different subject**, not to inherit them. This file says which ones held, with the evidence that
settled it, and which ones only looked like they had.

The subject changed completely: a doorway with two figures giving way, vs. two people carrying a
mattress down an outside stair. Nothing about the composition transferred. That is what makes it a
test.

---

## Transferred, and the evidence is a measurement

**1. `vector_visibility.visible_regions` — the one thing worth coming back for.**
89 cel pieces over 2,686 faces resolve to 128 visible paths. Nobody computed an intersection by hand.
The strongest evidence that this is real occlusion and not a lucky stack comes from the r4 cold read:
reader-g measured the load's new side band as **absent for x 350–425 and present again at x 430**, the
gap being exactly where B's forearm and hands cross the slab. That is the depth engine cutting one
piece against another — the transfer claim, checked by a reader who did not know the depth values.

**2. `Cel.piece(ink=...)`'s backing at depth − 0.9 — carried, unmodified.** No stroke exists anywhere
in the shipped SVG; every contour is a shape the engine can cut. Verified by scanning the SVG: 129
paths, 0 strokes (r5).

**3. `paper()` + one `SCALE` — carried, and it worked better than in the doorway.**
`world.py` derives the paper from the subject (297 cm tall × 232 cm wide at 2.6 px/cm → 640×700)
before anything is drawn. The doorway slice's FRICTION says picking paper first cost it a re-frame and
left a fifth of the sheet empty. Here there is no empty fifth and no re-frame: constant `PAPER_W` was
never edited. **This is the one lesson that transferred as a procedure rather than a warning.**

**4. `limb.raster` — deterministic, headless, no browser.** Two builds (in place and clean room) are
byte-identical to the shipped SVG and PNG. The third run is the opposite kind of check: with
`HAUL_FORCE_NO_RASTERISER=1` it must **fail** and write no PNG, which is what proves the first two are
reading a real output rather than a stale file. It is not a third successful build — an earlier draft
of this sentence said all three matched, and that was wrong. On a host with no Chrome this is the only
reason the picture exists. Unchanged from the doorway's verdict: the most valuable file in the repo
for this kind of work.

**5. The unprimed-reader loop — transferred as an instrument, and it is the reason this frame improved
at all.** Eleven cold-read reports across r0–r4 drove four revisions — r1, r2, r3 and r4 (r1 exists
purely to answer three reads of r0; r5 is the answer to r4's three). The r0 round found the detached far hand, the collar-knob and the shoulder
wing — none of which the author could see. That mechanism works.

---

## Transferred as a warning only — the safety net never fired

**`figure.elbow()` raising `cannot reach`.** The doorway FRICTION ranks this high: the solver refused
twice and both refusals were real modelling errors ("never stretch a limb to fit a number").

Here it **never raised once**, and this is measured by running it, not by inference. The arms used are
32 + 28 = 60 cm (A) and 31 + 27 = 58 cm (B):

| grip | shoulder→hand | reach | slack |
|---|---|---|---|
| A near | 49.6 cm | 60 | 10.4 |
| B near | 31.8 cm | 58 | 26.2 |
| B far | 19.7 cm | 58 | 38.3 |

Every grip is slack by 10–38 cm, so the solver's own `cannot reach` branch was unreachable in this
slice's geometry. B's near hand in particular sits 31.8 cm from a 58 cm shoulder, i.e. the arm is bent
past half — which is why his elbow could be placed low and out with no complaint. The guardrail
transferred intact and **taught nothing**: it only speaks when the geometry is pushed to its limit, and
this frame's geometry never was.

**The honest version of the lesson:** the value was not the *assertion* (it never asserts), it was that
the author knew the arm could not be stretched, and therefore never drew a grip the body could not
reach. That is a constraint on the drawing, not a check on the build. It does not appear in any report
field, and a slice that only ran `verify.py` would never learn it.

---

## Did not transfer — the doorway's specific answers, and why

**1. "One depth per piece is a lie for a doorway" — transferred as a general rule, and the rule is
not about doorways.**
That FRICTION entry concluded *doorways* need splitting in plan. What actually generalizes is the
sentence underneath it:

> **Any solid whose silhouette is not convex must be drawn as one stepping outline, not as its faces
> placed next to each other.** A wall with a hole is one case; a stair flight is another.

Both halves of that appeared here, and I checked them rather than repeating them. The wall was split
into four rectangles around the window (`parts_stair.wall()`), and the frame has no pale stripe across
its middle — the doorway's failure mode, avoided where the lesson was learned. The flight was *also*
built as one stepped silhouette (`stair-block`, one polygon stepping down through every riser and
tread), with the lit tread bands drawn on top of it.

What a reader saw on r3 was three tread fragments at three widths — 37, 54, 48 px at x 1–38 / 68–85 /
115–186 for the landing, then 188–254 and 256–303 below. That looks like the doorway's failure. It is
not: measured on r3 **and** r4 (identical, the flight was not touched in r4), each band's ends abut the
next band's start across a 2–4 px gap — 186→188, 254→256 — so the run *is* continuous, and the gaps are
the rail posts and A's legs standing in front of it. The reader was describing occlusion, correctly,
and I would have recorded it as a geometry defect if I had not measured. The real defect next to it is
that no post is capped and nothing explains the posts, which is what made a reader call them
"unexplained".

R6 in `parts_stair.py` is the stepping-outline fix, arrived at from scratch in this slice, because the
doorway's wording was about doors and did not point at stairs.

**2. "Hands below ~30 px read as a ladder" — the number is wrong, the instinct is right.**
This frame's hands are **17.9 × 17.4 px**, comfortably under the doorway's 30 px floor, drawn as a mitten
(`b-hand`, `hx±3.2`). Cold readers still read them as hands: r3's reader described "four finger ridges
and a flat palm" at the right grip, and r4's team read the near grip as a hand at 1×.

Measured at 16× on A's hand, the cause is visible and it is not size. Nothing here is drawn as a
finger: the hand is one solid pad, and the four ridges are **1–2 px ink lines with 1–2 px gaps** lying
on it. Enumerating the skin runs across that hand gives 7, 2, 2, 1 px at x=96 and 4, 2, 2, 1 px at
x=104 — i.e. thin lines on a body, which is a knuckle crease. Four *separate outlined fingers* at this
scale would be 2 px wide with 2 px gaps and would read as the ladder the doorway slice hit.

So the rule to document is not a hand width and not a band width. It is **draw the hand as a pad and
put at most four hairline creases on it; never draw fingers as outlined shapes below roughly 20 px of
hand.** The doorway's 30 px was a symptom of trying to draw fingers, not a limit of the medium. This
frame passes that test at 18 px.

Caveat, so this is not overstated: both r3 and r4 readers called the grips *weak*. The hands read as
hands; they did not read as **closed on** the load. That distinction is the next section.

**3. "A second mass at the coat's value will merge with the coat" — transferred, but the number did
not.** The rule held (the frame has exactly one pale field). Its *instances* were new: a sleeve value
step at `shade(COAT, 1.22)` read as a separate grey garment and was reverted, and the slab's side band
had to be quantified as a fraction of the cross-section (`SIDE_PX = 11`, ≈10 %) rather than given a
value ratio. Reader-g measured that band at **8–9 px, 7.4–8.4 of a 75.9–82.5 px section**, and judged it
the object's own surface, not a second prop — the fraction was the thing that decided it.

**4. Nothing tells you the report can be right while the picture fails.** This is the doorway slice's
deepest finding (a hand at the correct centimetre that does not read as gripping), and it recurred here
in a stronger form. `build-report.json` asserts `hand_span_cm 123.9`, `b_hand_inboard_of_end_cm 14.11`,
`load_thickness_cm 24.17` — all true, all computed, all consistent — and after four revisions the r3
reader still wrote: **"no evidence anyone is bearing weight."** Every number is correct and the frame
does not show weight. That gap is not a bug in either file; it is the boundary of what a report can
guarantee, and it should be stated in the method's docs, not rediscovered per slice.

---

## What this slice added that neither slice had

**The frame can be technically verified and still not say what it means.** `verify.py` proves the bytes;
only an unprimed reader proves the sentence. The two checks are not substitutes and neither is optional.
A slice that ships with a green `verify.py` and no cold read has checked nothing about whether the
picture works.

**A defect class nothing in the loop catches: the invalid colour.** Until r5, `haul/figure.py::shade()`
did not clamp above 255, so `shade("#3c3a36", 2.1)` returned the nine-digit string `#112112113`.
`rail-top` used it; librsvg dropped the fill and the handrail's lit edge — the one high-contrast line
that makes a rail read — was **not in the picture**. `verify.py` was green on it, every report field
was green on it, and **six revisions and eleven reader reports** passed over it (r0–r5 shipped the
invalid colour; all eleven reads of r0–r4 missed it).

Measured, per revision, on the shipped SVGs and PNGs (`grep` for non-6-digit hex; count of pure-black
pixels):

| r0 | r1 | r2 | r3 | r4 | r5 | r6 | r7 | r8 | r9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 bad hex, 163 black px | 1 / 139 | 1 / 139 | 1 / 120 | 1 / 86 | 1 / 86 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

The clamp (`figure.py::_chan`) landed in **r6**, not r7 — `REBUILD.md` said r7 in its first draft and
the PNGs disagree. It was found by grepping the shipped SVG for colours that are not six hex digits.
**That grep belongs in the method's checks**, alongside the byte comparison, because it is cheap,
mechanical, and caught something eleven cold reads did not.

**Stale pointers.** `verify.py` once hard-coded `evidence/r0` and reported four false `MISMATCH` lines
against a correct tree (false failure, not false pass — fixed to pick the highest `rN`). And this file
was cited by `haul/world.py:17` ("see REUSE.md") for the whole life of the slice while not existing;
`REBUILD.md` cited `NOTES.md` in two places for facts that had no file behind them either. Both files
are now written and no citation dangles. A one-line check that every `.md` named in the source exists
would have caught it, and belongs next to the byte comparison.

---

## The cost, honestly

Five revisions were read (r0–r4): eleven cold-read reports, one subject. r5 was never read — it was the
answer to r4's reads. Across the whole slice that is nineteen reads of nine revisions by sixteen agents
(`READERS-ON-THE-FRAME.md` has the index). Three revisions (r1, r2, r5) fixed defects that were
*invisible to the author and obvious to a reader*: r1 answered three r0 reads in one pass, r2 killed the
sleeve cape via the tube fillet, r5 gave the landing the mass a reader had measured as missing. That is
the loop working at its best.

One revision (r3) attacked the weight failure and did **not** succeed — readers still do not see weight
in r3, r4 or r5. One (r4) added the thickness the r3 reader explicitly asked for and delivered it: two
readers independently measured a 76–86 px perpendicular section with an 8–9 px near-edge face.

The ratio is the honest headline: of the five revisions after r0, four were driven by a read (r1, r2,
r4, r5) and one by a number (r3, the weight fix) — and the one driven by a number is the one that
failed. Weight is not addressable by
editing the figure that does not read as heavy; it needs a new element, which is why it is still open.

What I would do differently: run the invalid-colour and stale-citation greps first, before the first
reader, because both are one-line checks and both stayed in through six builds. And accept earlier that
"does it read as heavy" is not a report field, so it needs its own measurement — a per-grip contact
patch, or a shadow under the load — rather than another revision of the same figure.
