# NOTES — the frame, now `evidence/r15/` (r13's sections kept: their numbers are quoted)

640×700, 82 cel pieces, 2,052 faces, 118 visible depth-resolved paths, no strokes, no clip, no paint
order. Built by `build-haul.py` → `vendor/vector_visibility` → SVG → PNG via librsvg. `verify.py` runs
it **twice for byte equality** — once in place, once from a source-only copy in an empty directory —
and a third time with the rasteriser deliberately removed, which must **fail** and write no PNG. The
third run is the check that cannot be fooled, not a third successful build (`REBUILD.md`).

Revision history, in one line: r0–r5 fixed the load's *shape* (thickness, side band, the landing's
mass) from eleven cold reads of r0–r4; r6–r11 fixed the *grip* from twelve more, and got the hand
geometry right while never making it read; r12 moved the *carriers* instead; r13 found the hand's
outline had never been the width its own source claimed; r14 stopped tuning the hook and put the hand
**under** the load, which is the first change aimed at the thing readers actually kept naming; r15 fixed
the two things the blind read of r14 named *besides* the hands — a newel post and a sleeve cap that each
read as a false support next to the real one — and moved no hand at all. Twenty-five reads of thirteen
revisions by twenty-two agents up to r13; r5 was never read (it was the answer to r4's reads); r14 and
r15 have one blind read each. Everything from "What the measured numbers say" to "r5 — what changed"
below is the r4/r5 round and is kept because cold reports quote its coordinates; the r6–r15 sections are
the current state of the claims.
Two men carry a mattress down a short flight of outside stairs. A, up on the landing, holds the upper
end with one hand; B, two steps down, holds the lower end at waist height. Only the near hand of each
is drawn — a far hand behind a 63 px slab cleared the contour by 3–4 px and read as debris, so r1
deleted them and nothing has brought them back. The slab runs diagonally across the frame, crossing
the handrail and the dark window behind.

**The honest limit, stated up front:** the frame shows the haul, and after twelve revisions that is all
it is allowed to claim. Whether it shows *weight* is a question for blind readers, and the answer has
never been a clean yes: r3's readers said no, r4's found thickness where they had found flatness,
r7/r8's found no grip, and r9 changed the lean and the droop to give them something to see. The
measurements below are what the drawing guarantees; the readings are what people actually got.

## What each revision was for

Each step was a whole-picture change made after a cold read, not a polish pass.

- **r0 → r1.** Three cold reads of r0 stopped on the same three things: a detached brown wedge above
  the load that was B's far hand, a "knob under the chin" that was a collar drawn below the neck, and
  a pale wing at A's shoulder that was the slab's end roll. None of the three was guessable. r1
  removed both far hands (a grip that can only be read as debris is not drawn), reseated both
  collars onto the collar line, and moved the slab's top end 11 cm down its own axis.
- **r1 → r2.** B's sleeve was 73 px across the elbow against a 21 px nominal — it read as a cape
  larger than his head. Cause measured, not guessed: `taper()` offsets each run of a spine along its
  own normal, so at a bend the two inner side lines never meet and the polygon between them fills;
  `smooth()` then rounds the notch away. `haul/tube.py::limb()` fillets the spine *first* and offsets
  after, so width stays nominal through the turn. Straight runs are bit-identical (`probe_tube.py`).
- **r2 → r3.** Three changes, all from the read: legs became hip → knee → ankle with a real joint and
  the hip 7 cm lower (a straight leg is what "standing in a doorway" looks like); B's grip moved from
  0.87 to 0.95 along the load, from 26.0 cm inboard of the end to 14.1, which puts his elbow out on the
  load's side and low instead of across his own face; and the load was pinched 13 % at each grip and
  bulged 16 % mid-span,
  because a constant half-width is a rectangle, which is the one shape a board and a mattress agree
  on. Ticking was re-laid in the surface frame (local normal × that station's width) instead of a
  constant y offset, which had made straight rails across a bulging face — the strongest remaining
  "board" cue.
- **r3 → r4.** The load got a visible side band on its lower edge (`SIDE_PX = 11`, about a sixth of
  its thickness) so the object has a depth and not only a flat silhouette. Measured by a cold reader on
  r4: the band is 8–9 px, tracks the face at a constant 3–5 px offset, is cut where B's forearm crosses
  it and present again beyond, and wraps the nose's underside — so it reads as the slab's own surface,
  not a second prop. Nothing else in the geometry moved between r3 and r4: `hand_span_cm` (123.9) and
  `b_hand_inboard_of_end_cm` (14.1) are identical in both reports. B's grip went out to the end in
  **r3**, not here.

**A claim in `parts_b.py` that the arithmetic does not support.** The source comment says the cape was
"partly a grip-placement bug", and the first version of this note repeated it. It is not: with a 31 + 27
cm arm, a shoulder-to-hand span of 25.18 cm (r2) puts the solved elbow **25.8 cm off the chord**, and a
span of 31.8 cm (r3) puts it **24.1 cm** off. Moving the grip out barely changed the forced excursion,
so it cannot be what fixed the cape — `tube.limb()`'s fillet did that in r2, before the move. What the
move changed is the *direction* the excursion points, which is why B's elbow now clears his own face.
The distinction matters because "move the grip to fix the sleeve" is the wrong lesson to carry away.

Rejected after trying, and worth not retrying: a value step on B's near sleeve (`shade(COAT, 1.22)`
read as a separate grey garment on a brown jacket — worse than the cape it fixed). The elbow's
legibility has to come from the outline, which is what the fillet does.

## What the measured numbers say

`build-report.json` makes the grips arithmetic rather than prose (full table in `REBUILD.md`):
thickness 24.17 cm, length 147.23 cm, ratio 6.09 (r0 was 8.42 — a plank's proportion, and the reason
no reader could name the object), hand span 123.9 cm, both hands inboard of their ends by 12.0 and
14.1 cm. On paper the load measures ~75 px thick over ~380 px long at mid-span, ~5:1, with a band of
8–9 px below the face for the side. It bows 10–12 px at mid-span, which is visible.

What those numbers do **not** establish: that a hand reads as gripping. A hand can sit at the right
centimetre and still read as laid on a surface. That is `REUSE.md`'s subject.

## What a cold reader gets without any prose

From the r0/r1/r2/r3 rounds (each reader opened only one PNG and its own crops; every report names
its sha256):

1. **Two people carrying one long pale thing down a flight — pass, every round.** Nobody missed the
   action, the two figures, or the level difference between them.
2. **What the object is — the one claim that never fully settled.** r0: "board", then "mattress" late.
   r1: "stiff ribbed panel", never named. r2: left end and right end behave differently, flat panel
   across the middle. r3: "soft-shaped, drawn as flat", split by the rounded nose at the right end.
   Three readers reached *soft* on the same evidence and none was confident. The direction of travel
   of that evidence is what produced r3's pinch/bulge and r4's side band.
3. **Does it look heavy — no, and this is the frame's real failure.** r3 named it: no shadow anywhere
   in the frame, neither grip encloses the body, no elbow at a bracing angle, both spines upright.
4. **Who bears more — nothing drawn distinguishes them.** Both figures are near-mirrors; no tilt break
   at either grip.
5. **The stairs — legible, but no reader was sure where they end.** r3's reader measured the tread
   bands as three different widths and called them "fragments that do not stack into a run". I re-measured
   that and it is not right: the bands abut across 2–4 px gaps (186→188, 254→256) and form a continuous
   flight; the gaps are the rail posts and A's legs standing in front of it. What the reader was really
   reporting is that **nothing explains the posts and nothing caps them**, so the flight reads as parts
   even though it is drawn as one. That is the defect to carry forward, not a broken run.

The r4 round, which is the one that counts for the shipped file, is the section below.

## r4 cold reads — three independent readers, one PNG, no prose

Each opened only a copy of `evidence/r4/artwork.png` (`7a50d680…`) plus crops they cut themselves.

**1. Thickness now reads — all three, by different methods.**

| reader | stations | perpendicular thickness | verdict on the band |
|---|---|---|---|
| g | x 170 / 250 / 330 | 77.8 / 82.5 / 75.9 px | same object's own surface strip |
| c | x 150 / 280 / 440 | 79 / 86 / 66 px (recomputed, see below) | near-edge face, present across the length |
| b | — | "right lobe reads as a rolled end" | depth asserted by overlap only |

Reader-g established the band is the object's own surface by three tests: constant 3–5 px offset from
the face, its own dark outline on both sides, and occlusion behaviour — absent for x 350–425 where B's
forearm crosses, present again at x 430, and wrapping the nose's underside. Reader-c reached the same
conclusion independently ("bounded by dark lines above and below, follows the rounded end curve").
That is two readers agreeing on a measurement neither author suggested.

*Correction to reader-c's arithmetic, recorded so nobody quotes the wrong number:* c reported 89.9 /
97.9 / 75.1 px by **dividing** the vertical span by cos(20.4°). Perpendicular thickness is vertical
**times** cos — 79.0 / 86.0 / 66.0 px. The raw vertical counts (84.3 / 91.8 / 70.4) are sound and
agree with g; only the conversion direction was wrong. The ~7 % inflation does not change the verdict.

**2. The identity did not settle, and the readers split.** b: "still only a LEANING identity" — two
tan bands plus three grey cross-seams at x 250 read as slats on a cover, while the right lobe (x 395–462,
separate lower lip from x 424) reads as a rolled end. c: **rigid**, on the strength of the constant 8–9 px
near-edge band and straight contours (residuals ≤3 and ≤6 px). g refused to name it. So the object is
now measurably *thick* and still not nameable, which is the honest state of that claim after five builds.

**3. The posture/weight failure survived r4.** b measured it hardest: the slab's top edge is straight
to ≤4.1 px over 280 columns, neither body leans (A's head centre 74 vs coat centre 74→71; B's head 368
vs torso mid 344–357 over 300 rows), and there is **zero cast shadow** — the floor under A at y 500 is
exactly the background value, and under B at y 650 exactly the tread value. Both figures' soles sit at
one row each (A 492/496, B 644): still, not walking. c agrees the load-bearing chain is not shown:
"grip is visible and load-bearing chain is not" (no elbow). This is the frame's real unsolved problem.

**4. The one structural defect, found by b and confirmed by measurement.** b reported "no riser between
A's landing and tread 1"; "B stands on a block whose fill is not the tread colour, so it reads as a
platform." I verified this directly rather than taking it on report: x 0–186 was **34,827 px of bare
background** from y 492 to the street band at 681. Root cause named: `parts_stair.flight()` closes the
*flight* down to the street with `stair-block`, but the landing was only ever given a lit top band and a
nosing — it never got a mass. That is a one-polygon omission, not a perspective error. Fixed in r5
(below); after the fix the same region has 372 px of background left, all of it A's boot sole.

**5. b also corrected their own r0 read, which is worth keeping.** In r0 they had let a shared diagonal
carry a "walking" inference; in r4 they fitted the load's top edge (slope 0.3589, 19.7°) and found it
does not match the tread noses at all, so the fit refuses the inference. That is a reader applying the
right test to themselves, and it holds whichever nose slope you use: from the world constants the drawn
noses descend 18 cm per 26 cm tread, i.e. 0.69 on paper (34.7°), and from the rendered band tops 47 px
per 68 px, the same 0.69. My earlier draft quoted b's 0.47 (25°) as if it were established; it is b's
measurement and I have not reproduced it, though the conclusion — load and stair are not parallel, so
the stair cannot carry a motion reading — is over-determined.

## r5 — what changed, and what deliberately did not

r5 adds **one polygon**: `landing-block`, the landing's mass from `LANDING_Y` down to `STREET_Y`, in
the riser face's own value so it reads as the landing's side and not a new object. 90 pieces, 2,690
faces, 129 paths. Verified: `verify.py` reproduces r5 in place and in a clean room, and the negative
control fails as it must.

Nothing else in the picture moved. In particular the two defects recorded below were left in place,
because both would change the drawing rather than repair an omission, and r5 exists only to close the
hole a reader could measure. They are the honest boundary of this slice, not oversights.

**Deliberately not fixed, and why.**

- **`shade()` does not clamp** (`#112112113`, the rail's missing lit edge). Fixing it is one `min(255,…)`
  and it would *brighten the rail* — a visible change no reader has asked for. Bundling it into r5 would
  mean the revision that closes a reader's structural finding also silently changes an unrelated edge,
  and then nobody could tell which change a later read was responding to. One defect per revision.
  Recorded in `REBUILD.md` with the exact call and the 86 black px it still produces in r5.
- **Weight/posture.** Readers still do not see weight. The fix is not another grip nudge — it is a
  contact patch or a shadow under the load, i.e. a new element, and that is a different build's worth of
  work with its own reader round. Left as the slice's stated open problem.

## r6–r9 — the grip and the posture, eight more cold reads

The r4/r5 round fixed the load's shape. It did not fix the thing the readers who were asked about the
grip kept failing: by r6–r9 nobody asked believed anyone was holding it, and nobody believed it weighed
anything. (Scoped deliberately — see `READERS-ON-THE-FRAME.md` Finding 1: eight readers were asked the
enclosure question and all eight said no; the other reads were asked about the material, the stair and
who is where, and never put the question.) r6–r9 are four whole-picture
revisions aimed at those two claims, and each change is a measurement rather than a preference.

- **r6 — the grip becomes one hook.** `haul/parts_grip.py` now owns the hand: the grip is solved
  first and each arm is solved *to* the solved wrist, so a hand cannot drift off the edge by a datum
  error. It also fixed the datum bug itself — `GRIP()` used the nominal half-width while the drawn
  silhouette is pinched at the grips and bulged mid-span, so every earlier hand sat 2–5 px off the
  edge it was supposed to be on. Hands went from laid-on blobs to closed mitts.
- **r7 — `world.contour()`.** One function returns the slab's *drawn* edge; the load's shape, both
  near hands and the arm roots all read it. The droop was windowed (`FREE_DROOP`) to be zero at the
  grips, because a carried slab is pinned where it is held. **Measured on r7: still no grip.** Two
  readers independently found the same thing, in their own words — the skin never crosses the pale
  face, and no part of the object is visible between any two digits.
- **r8 — `TIP_BANDS` 1.55 → 1.02.** Both r7 readers named the fingertips as their single weakest
  element ("a lobe hanging free in the air", "a claw poking the near edge"). Measured: at 1.55 the tips
  ran 6.1 px past the 11 px side band, putting 33 px (A) / 58 px (B) of skin over bare background. At
  1.02 that is **0 / 0 px** while the skin still straddles the edge. The tips were fixed; the grip was
  not — both r8 readers said the hands abut the edge rather than enclose it.
- **r9 — `SAG` 12 → 15 cm, B's hip 8 cm toward the load.** Both changes come from r8's readings.
  `SAG`: an earlier note claimed the sag's *sign* was wrong. It was not — the spine does droop, and the
  +23 px a reader measured was the thickness bulge, not the bow. So 15 cm is a dose, not a fix; the
  mid-span droop goes 34.6 → 42.3 px. B's hip: `R14`'s comment said the trunk leaned back 8 cm, but
  `B_HIP` and `B_NECK` both sat at x = 22, so the measured lean was **−0.0° in every revision from r6
  to r8** — a comment, not a pose. With the hip at x = 30 the trunk is at −7.7° (hips forward under the
  load, shoulders back) and the front knee at 135° instead of 144°.

**What r9 still does not do, measured on the shipped PNG (`probes/enclosure_test.py`):** in **14
rows at A and 6 rows at B the load's pale face is visible on BOTH sides of the hand.** That means each
hand is painted on the load's flat face with the load continuing past it, not across its silhouette —
there is no edge under the digits to be gripped. Skin bboxes: A (102,242)–(119,272), 137 px; B
(400,359)–(428,382), 123 px.

An earlier version of this paragraph quoted a different number — "0 rows with pale between two skin
runs" — as evidence the grip was absent. It is a real measurement and it answered the wrong question:
one row cannot show a hand crossing a contour that runs at 20°. The both-sides test replaced it, and
the two give opposite pictures of the same two hands. The hand no longer floats (r8) and the bodies
finally lean (r9); whether either reads as weight is what the r9 readers were asked, not a claim this
note makes.

**Two stale claims earlier in this file, corrected here rather than deleted.** (1) The `shade()`
overflow under "Deliberately not fixed" and "Known defects" is **fixed**: the clamp landed in
`haul/figure.py::_chan()` in **r6**, not r7 (measured on the shipped SVGs and PNGs: the invalid
`#112112113` is present in r0–r5 and gone from r6 on; pure black px run 163/139/139/120/86/86 for
r0–r5 and 0 in r6–r9), and r9 renders **0 pure black pixels**. The r5 note argued for one
defect per revision; that was right for r5 and is now spent. (2) The r5 section says the weight
failure needs "a new element" (a shadow or a contact patch). r9 took the cheaper half instead — a real
counter-lean — and r10/r11 drew the shadows the r5 note asked for: r10 the load's shadow on the wall,
r11 a ground shadow under each carrier. Neither is a contact shadow at the grip, and that remains the
defect the third item under "Known defects" records.

## Known defects in the shipped frame

Measured on `evidence/r9/artwork.png` unless a line says otherwise.

- **The grip does not read as closed digits — and the number that used to be quoted for it was the
  wrong number.** The old line here said the load's pale face is visible on both sides of the skin in
  14 rows at A and 6 at B (`probes/enclosure_test.py` TEST 3). That test cannot answer the question: the
  slab runs *along* the row, so pale sits on both sides of any hand anywhere on it, gripping or not; it
  counts "the load extends past the hand". It also moved the wrong way on a better picture (r9 A 14/B 6
  → r10 A 13/B 14), which is how the defect was caught. The replaced test, `probes/edge_seen.py`,
  measures against the slab's own drawn edge and separates three states per column. On r13: A shows the
  edge through the hand in 6/20 columns, cuts it with skin in **9/20**, and hides it in 5/20; **B shows
  the edge through the hand in 1/24, cuts it in 12/24, and hides it in 11/24**. That is the first
  revision where the hook is the largest state at both grips (on r12 it was 4/15 and 1/22). Whether a
  person sees it is a separate question, and not this number's. **r14 retires this line of attack:**
  the hand goes under the load, so the hook state necessarily goes to 0/12 and 1/12 and the criterion
  becomes `probes/hand_support.py` (on the face vs supported). The r12–r13 records above are kept
  because the numbers are quoted; for the shipped frame read the r14 section at the end. B's hand and cuff still merge into one
  brown mass at 1:1, and no reader of r11 found fingers there. Moving the hand is not the fix — `GRIP_U`
  and `HEEL_CM` were both tried and rejected by measurement (the palm buries under the carrier's own
  coat, or the mitt collapses to a sliver).
- **Object contact at the grip is not drawn at all**, and the two obvious ways to draw it were measured
  out in the r12 round: a shorter fingertip and a contact shadow moved onto the band both made the
  band-colour measure worse. At this grip geometry the fingertips already reach the band's outer edge, so there is no
  surface for a contact shadow to sit on. Stated as a limit, not as a to-do: nothing in this picture
  shows the load's weight pressing into a hand.
- **A's hand has no drawn wrist.** Reader r (r9) is the first to name it: background (93,98,92) sits
  directly under the hand at (110,279), and 0 skin pixels are 4-adjacent to any coat colour, so
  nothing joins the hand to the cuff. The hand reads as attached to the load, not to the figure.
- **The handrail's termination is crossed by B's sleeve.** The newel is drawn (r7) and the rail's lit
  edge exists (r7), but at 5× three vertical elements share 30 px, so the rail's end reads as a post
  beside him rather than as the rail landing on it. A composition problem, not a missing polygon.

## The friction this picture cost

`REUSE.md` — written against the method, not the picture: which parts of the doorway slice transferred
and which only looked like they had.

## r10–r12 — the round that moved the carriers (superseded by r13 below)

Readers of r10 and r11 split on weight in the same way, twice, and named the same dissenting cue both
times: A stands upright. t on r10f: "the left worker stands dead upright … two halves of the drawing
disagree about the weight." u on r10f: "the left figure stands almost upright, one hand, no knee bend,
no lean … any reader who lands on 'light' is probably reading that figure." x on r11 said HEAVY 0.55 and
y on r11 said LIGHT 0.6, for exactly that reason.

So r12 does not touch the hand geometry. It gives A the brace B already had, dialled to A's smaller
scale, and it moves B's knuckles to mid-band where r21b's own argument had put them. The numbers:

| | r11 | r12 |
|---|---|---|
| `a_trunk_lean_deg` | −0.5° (upright) | **−8.5°** (counter-lean, hips forward) |
| A near shoulder→hand | 34.14 cm of a 60 cm arm | **unchanged** — the hand does not move |
| A front knee | 137.9° at the shipped offsets | 4 cm further forward, 4 cm lower hip |
| B knuckle station | 1.10 cm of a 4.23 cm band | **2.10 cm** (mid-band) |
| band colour below the hand | A 11/17 · B 14/26 | A 11/17 · B 14/26 |

A's brace was measured before it shipped, twice: `study/try_a_brace.py a1` builds it as a variant of the
r10f source and prints lean, knee flexion and shoulder→hand span, so the pose change and the grip were
never the same question. The last row is the honest part: **r12 does not improve the grip measurement at
all.** It improves the pose and it makes B's finger notch visible. The grip number it inherits is r11's.

### Two cues that were built, measured, and thrown away

Both were plausible, both were arithmetic, and both were wrong. They are recorded because this slice's
recurring failure is exactly this shape: a geometric story that survives a calculation and dies against
the PNG.

1. **Shorter fingertips.** `across_tip` reached 4.32 cm while the band's outer silhouette is 4.23 cm, so
   the tips replaced the band's ink exactly. Predicted: pulling `TIP_BANDS` 1.02 → 0.62 would leave band
   colour outside the fingers. Measured: band-below-hand A 65% → 71%, **B 56% → 48%**. The premise was
   wrong because the palm sits 5.40 cm up the face, so the band shows under the hand regardless of tip
   length. Reverted.
2. **The hand's contact shadow, moved onto the load.** It was found to span 4.37–5.37 cm — 0.00 cm of it
   on the 4.23 cm band, all of it on bare background, for ten revisions. Moving it inside the band was
   built and measured: band-below-hand **B 56% → 36%**. The shadow eats the very band colour that proves
   the load continues past the hand. Reverted.

The geometry these two share is worth keeping: at a grip where the fingertips already reach the band's
outer edge there is **no surface outside the fingers and inside the band** for a contact shadow, and no
way to shorten a digit that makes the edge more legible. Contact at the grip is not shown, and cannot be
shown by either of those knobs, in any revision up to r13.

### What is still open

B's grip, still. r13 moves the hook state at B from 1/22 to **12/24**, so the geometry is no longer the
open item there; what remains is legibility — B's hand and cuff still merge into one brown mass at 1:1,
the owner said as much on r10f ("I read 'supporting' first and only then find the fingers"), and no
blind reader of r11 found fingers at B. Reader z on r12 added a second, different complaint: the lower
hand's wrist runs in from x 395–405 so the hand presses *sideways*, and no object pixel sits outside its
footprint — the hand could be mime-posed. r13 widens the wrist station at both grips, which is the same
side of the hand that complaint is about, but it changes no angle: whether B's hand now presses up
rather than across is the question its own read has to answer, not a number in this file.

The object's name is still a guess in every read, and the detached pale patch at x 93–107 / y 260–271 —
flagged by both r11 readers as the first thing that breaks the picture — is not debris: a depth-engine
probe puts it on **`load-side`, the slab's own side band at its far end**, seen past A's fist. It is a
legibility defect in the end cap, not a stray polygon.

## r13 — the hand was never the size its own source claimed

The r12 round ended with a measurement nobody had questioned: the hand is 24.7 px wide along the slab.
The source documents `wide` as *half* the hand's width — 6.55 cm, 13.1 cm, 34 px — and then uses it as if
it were a quarter: the outline spans `pf` −1.00..+0.45, i.e. 1.45 of the 2.0 half-widths. Three lobes
across 24.7 px are 8 px each. The file records twice, from earlier rounds, that hands below ~30 px read
as a ladder and that four lobes across that width render as a rake; both notes were written about the
*lobes* and neither was traced back to the outline being a third narrower than its own spec.

So r13 moves one number, `wrist_p` 0.45 → 0.95, and nothing else about the hand: the fingers stay where
they are, on the drawn edge, because that is what they are placed against. The wrist moves out to the
station the file names. 24.7 px → ~34 px.

| | r12 | r13 |
|---|---|---|
| hand columns (A / B) | 15 / 22 | **20 / 24** |
| hook state, A (edge cut by skin) | 4/15 (27%) | **9/20 (45%)** |
| hook state, B | 1/22 (5%) | **12/24 (50%)** |
| edge visible through the hand, A / B | 53% / 50% | 30% / 4% |
| band colour below the hand, A / B | 64% / 53% | **71%** / 53% |
| skin over bare background (strict) | A 0 | A 0 |
| faces / PNG | 2,101 / 58,273 B | 2,097 / 58,019 B |

The fall in "edge visible" is the point, not a regression: the edge shows *through* the hand only where
the hand is behind it. A wider hand in front of the edge should hide it more and cut it more, and that is
exactly the pair of numbers that moved.

### Two values the picture could not afford, both named outside the build

1. **The window sill.** At `shade(P.WALL, 1.55)` it rendered #b6b8b6 (182,184,182) as a bar visible at
   x 104–124 / y 284–288 in r11 (95 px of that tone) and x 109–124 in r12 (68 px) — 21–23 px long, not
   the "146 × 7 px" this file printed earlier (that mixed the authored path width with the visible run),
   and directly under A's fist (y 246–275). It is 2/10/24 per channel off the load's side face #b4ae9e,
   not "two units". **Readers m (r7) and n (r8) named the bar**; z (r12) named it only as "I cannot
   explain"; the r11 readers (x, y) did **not** name it — y named a different patch at x93–107, which is
   the load's own end face. It was the fourth-brightest tone over 50 px in r12 (623, 620, 591, 548) and
   third among the flat fills, not "second-brightest". Now 1.16 → #777B76, continuous with the spill
   beneath it: 47–68 px of it remain in r14 at x 119–130, so the bar is still drawn; only its value moved.
2. **The rail.** `RAIL` #3c3a36 against `STAIR_RISER` #3f3d38 is a three-unit step, and the rail crosses
   riser faces for its whole run — so it disappeared into them. Its lit edge came out #9e9c9a, ten units
   from the tread's nosing #a8a296, so a rail's lit top and a step's nosing shared a value. Now #2f2c27:
   16–17 below the riser per channel and 46–54 below the wall (the "sixteen to nineteen below the wall"
   here earlier read the riser gap as a wall gap), lit edge #979593 seventeen units from the nosing.
   This is the "wrong colour number" the owner named, and it is the swatch file's own stated rule —
   materials are separated by value, not by detail — broken in the one place it could not be afforded.

### What r13 does not claim

It does not claim the grip reads, and r13's own read says so in as many words. aa (r13): "neither hand
grips — the left fist lies on the pad's face and the pad's end disappears under the coat cuff at x≈104,
not under the fingers", and it names the left grip x103–122 y244–272 as the single weakest element. That
is the sixth reader in a row to name that corner. So the number that used to be published as the
criterion is now the largest state at both grips, and a cold reader still does not see a grip: geometry
moved, the reading did not. The one claim of aa's the pixels refuse (a pale patch at x≈490–500) is
corrected in `readers/aa/EDITOR-NOTE.md` rather than edited out of its report.

It also does not claim the weight is convincing. The five reads of r10–r12 split three HEAVY (u 0.6,
x 0.55, z 0.55) to two LIGHT (t 0.6, y 0.6) — a coin, not a verdict — and both dissenters named A's
upright stance. r13 changes no pose.

## r14 — the hand goes under the load

The round that stopped tuning the hook. `probes/hand_support.py` on r13: **63% of A's skin has load
colour above it AND below it** (264 on-face of 417), and 53% at B (288 of 544). That is the signature of
a hand drawn in front of a surface, and it is what every cold reader meant by "laid on". Some skin does
hang past the load's bottom edge — A's columns x109–113 reach 35 px below it — so the defect was never
"no part of the hand is outside the object"; it is that **most of each hand is still inside it**, and no
amount of lobe geometry was going to change that, because the palm sat 5.40 cm up the face. (An earlier
draft of this section said "no skin pixel past the silhouette, not once". That was a summary of
`probe_under.py`'s column test carried one step too far; the pixels in `evidence/r13` refuse it.)

So `hand_hook` becomes `hand_under`, kept in the file as the record of the failure. Fingertips rest on the
band 1.2 cm past the drawn edge; the palm hangs past the band's outer silhouette (4.23 cm) so 8 px of skin
sit against background with the object on top of it. Measured on the shipped r14: **0 on-face / 115
supported at A, 0 / 194 at B**, `deepest_below` +18 and +26 px, against 264/153 and 288/256 on r13.

Supporting changes, all of them earning their place: a whole arm reaches each hand (A 0.90, B 0.88 of the
elbow→wrist chord — before, the sleeve stopped and the hand read as stuck to the load); A's body moves
behind the slab (depth 29–30 → 17.2–18.6) so that arm can pass in front of it, and A's trunk lean goes
−8.5° → −12.3° with the hip 73 mm lower; A's grip station moves inboard (`GRIP_U` 0.130 → 0.165) because
a hand under the very end would have nothing beneath it.

One construction note that cost a build: the hand's outline must stay **convex**. A concave multi-lobe
outline through `smooth()` folds and renders as a crescent.

**The risk this buys, stated as a number.** Visible skin on each hand drops sharply: A 417 px → **115**,
B 544 px → **194** (hand-sized skin components, `hand_support.py`). Some of that is the point — a hand
under an object is partly hidden by it — but 115 px is a small shape at 1:1, and the honest possibility
is that a reader now sees *no* hand at A rather than a supporting one. That is the question the blind
read of r14 has to answer, and it is not answered by any number in this file.

The two report fields the build now prints — `*_hand_tip_on_band_cm` and `*_hand_palm_below_band_cm` — are
the construction's **targets**: `hand_span()` returns the same pair for both grips by design. They assert
that the construction still puts tips on the band and palm past it. They are not a measurement of the
rendered hand, and the previous round's habit of treating a report field as the criterion is exactly what
this round replaces with `probes/hand_support.py` on the PNG.

## r15 — the two false supports, and what the read of r14 actually said

r15 is a small revision with one honest purpose: take away the two things a viewer could support the load
*with* instead of with a body. It moves no hand, and `probes/hand_support.py` reading identically on r14 and
r15 (A 0/115 +18 px, B 0/194 +26 px) is the measurement behind that sentence rather than a promise.

**What the blind read of r14 said** (reader `a`, `evidence/r14/READ.md`, on the exact r14 bytes).
It answered the question the round was built on favourably and specifically: the left end crosses the
shoulder with the slab's underside at y 225 against a coat outline at x 44–46, and the near hand meets the
*lower* edge with 1–2 px of outline between them, so the hand steadies the lip while the shoulder carries —
supporting, not gripping. The right shoulder is in contact: per column the slab's last row and the
shoulder's first row are 0–2 px apart, and the shoulder is drawn in front of the slab's lower half. Its
first pass reported a 3–15 px gap there and it corrected itself in the report rather than editing the error
away, which is the reason to trust the second number.

It named two other things, and neither is a hand:

1. **The load appeared to rest on the newel post.** At x 404–434 the slab's underside sat 1–3 px above the
   pale cap and the bar ended at x 434, so "the slab, not the person, seems to rest on the post there". The
   newel's only job is to end the handrail; at that height it was competing with B's hand. `CAP_DROP = 8.0`
   lowers it. Measured on the shipped PNG: the cap's lit tone (161,160,158) moves from x 400–407 / y 400–401
   to x 402–407 / y 420–422, and the slab's side band bottoms out at y 382–385 in both revisions, so the bar
   is no longer under the load. The post still lands under the rail's own end.
2. **A dark lump on the load's top face** at x 378–396 / y 308–315. The read guessed it might be the far hand
   "but at 1:1 it reads as a knot or shadow, not a hand", so it could not confirm B has two hands on the load.
   The lump is B's far-sleeve cap — `shade(COAT, 0.86)`, tone (61,49,40) — printed on the slab. It now ends at
   `toward(el, hand, 0.80)` and that tone is **0 px**.

**The whole delta, measured, not summarised.** r14→r15 differ in **349 pixels** in three clusters: x 398–409
/ y 398–424 (222 px, the newel), x 376–396 / y 308–313 (70 px, the sleeve cap), and 81 px of antialias along
the rail and the load's lower edge. Nothing in either hand, nothing in A's body (4 px of antialias at
x 52–55), nothing on the treads. Tone census moves only where it should: #3d3128 31 → 0, rail fill (47,44,39)
5,630 → 5,551 px, background (74,78,74) +138 px.

**What r15 does not fix.** The read's other finding stands: the load's right end overhangs. x 434–462 is a free
rounded end over flat grey `rgb(74,78,74)`, about 28 px with only a painted shadow under it. That is a
consequence of moving B's grip inboard in r14 and it is a composition problem; r15 does not pretend to have
solved it. The counter-lean question is also open, and the honest state is that one read of r14 is one read.

**What the read of r15 adds, and where it disagrees with the picture's author.** Reader `b` put the weight
on the shoulders on both sides and called it HEAVY — the same shape of answer as the r14 read, which is
what a second read is for. It then found the newel fix *partial*: the load's underside passes 2–3 px above
the other two rail posts (x 191–199, x 258–266) with gap tones within ~14 levels of the post fill, so the
gap "does not read as a gap". Measured here: 0 background rows separate load from post at those columns.
Those posts are unchanged since r13 — r15 lowered only the one the r14 read named. So the count for this
revision is: one false support removed, two left. Its overhang measurement (x 404–462) is wider than the
r14 read's (x 434–462); both agree that what lies under the free end is shadow, not a support, so quote
the range rather than either number.

**A claim this round retired.** Earlier drafts of README and REBUILD said "every hand in thirteen revisions"
was drawn in front of the surface. Run over all sixteen revisions, that is false at the start: A's hand
carries the on-face signature in r0–r13 (33–264 px), but B's reads `0 on_face` in r0–r3 and only picks it up at
r4. The claim that survives measurement is narrower and still the one the rounds were about: every hand a cold
reader was asked about, r6–r13, has it. r14–r15 are the first revisions where neither hand has a single
on-face pixel.
