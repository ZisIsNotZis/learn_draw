# NOTES — the frame in `evidence/r9/`

640×700, 82 cel pieces, 2,051 faces, 119 visible depth-resolved paths, no strokes, no clip, no paint
order. Built by `build-haul.py` → `vendor/vector_visibility` → SVG → PNG via librsvg. `verify.py` runs
it **twice for byte equality** — once in place, once from a source-only copy in an empty directory —
and a third time with the rasteriser deliberately removed, which must **fail** and write no PNG. The
third run is the check that cannot be fooled, not a third successful build (`REBUILD.md`).

Revision history, in one line: r0–r5 fixed the load's *shape* (thickness, side band, the landing's
mass) from eleven cold reads of r0–r4; r6–r9 fixed the *grip* and the *posture* from eight more.
Nineteen reads of nine revisions by sixteen agents in all; r5 was never read (it was the answer to r4's
reads). Everything from
"What the measured numbers say" to "r5 — what changed" below is the r4/r5 round and is kept because
cold reports quote its coordinates; the r6–r9 section is the current state of the claims.

Two men carry a mattress down a short flight of outside stairs. A, up on the landing, holds the upper
end with one hand; B, two steps down, holds the lower end at waist height. Only the near hand of each
is drawn — a far hand behind a 63 px slab cleared the contour by 3–4 px and read as debris, so r1
deleted them and nothing has brought them back. The slab runs diagonally across the frame, crossing
the handrail and the dark window behind.

**The honest limit, stated up front:** the frame shows the haul, and after nine revisions that is all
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

The r4/r5 round fixed the load's shape. It did not fix the thing every reader kept failing: nobody
believed anyone was holding it, and nobody believed it weighed anything. r6–r9 are four whole-picture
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
counter-lean. No cast shadow is drawn in any revision, and none is claimed.

## Known defects in the shipped frame

All three measured on `evidence/r9/artwork.png`.

- **The grip is painted on the load's face, not across its edge.** Measured: pale face visible on both
  sides of the skin in 14 rows at A, 6 at B (`probes/enclosure_test.py`, TEST 3). This is the honest
  limit after eight blind reads that asked exactly this question (r6–r9), two of which had already
  measured it unprompted on r3 and r4, and it
  is not fixable by moving the hand: shifting `GRIP_U` or lengthening `HEEL_CM` was tried and rejected
  by measurement (the palm buries under the carrier's own coat, or the mitt collapses to a sliver).
  The fix is for the hand to straddle the contour — tips on the side band, palm on the face — and
  `probes/enclosure_test.py` is the check that it landed.
- **A's hand has no drawn wrist.** Reader r (r9) is the first to name it: background (93,98,92) sits
  directly under the hand at (110,279), and 0 skin pixels are 4-adjacent to any coat colour, so
  nothing joins the hand to the cuff. The hand reads as attached to the load, not to the figure.
- **The handrail's termination is crossed by B's sleeve.** The newel is drawn (r7) and the rail's lit
  edge exists (r7), but at 5× three vertical elements share 30 px, so the rail's end reads as a post
  beside him rather than as the rail landing on it. A composition problem, not a missing polygon.

## The friction this picture cost

`REUSE.md` — written against the method, not the picture: which parts of the doorway slice transferred
and which only looked like they had.
