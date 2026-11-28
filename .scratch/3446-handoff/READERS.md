# What blind readers saw, and where they disagreed with me

Four readers were given one PNG each, no brief beyond "say what is there", and no access to this
directory or to `SELF-CHECK.md`. Their files are outside this slice, in `.scratch/3446-reader-*/READ.md`;
the hashes below were recomputed here with `sha256sum` from each directory's `frame.png`, not copied
from their notes.

| reader | frame given | sha256 | read |
|---|---|---|---|
| a | r19 | `1b8b0755…` | `READ.md` |
| b | r20 | `1fc7c59c…` | `READ.md` |
| c | **r21** | `15dfb360…` | `READ.md` |
| d | **r21** | `15dfb360…` | `READ.md` |

**Every read in this file is of r21 or earlier. r22 is now the shipped frame** (r21 with the carrier's
hands rebuilt, `SELF-CHECK-r22.md`) and **no reader has seen it**. What c and d reported about the
hands — "flat patches", "no fingers, no wrist", "the load looks unheld" — is exactly the defect r22
was built to answer, so their reports are the reason for the change and cannot also be its evidence.

Readers a and b read superseded frames: they are evidence about what was wrong, not about what ships.
c and d both read r21, independently, and they agree with each other on the thing that matters most
and are both wrong on two measured details (below). The rest of this file is unchanged: it is a
record of what they said, written before r22 existed.

## The three questions — where the readers land

All four readers, unprompted, answered the brief's three questions like this:

- **who bears it:** the left figure. a: "the weight is in the left man's arms and upper body … He
  bears it." b: "carried entirely by the right figure's one hand pressing down … and the left
  figure's two hands below its near edge" — b reads the load as *shared or inverted*, and says so as a
  guess, not a fact. c: "the load is carried by the left man plus the trestle, not by the pair."
- **who steadies:** the right figure, one hand, not carrying. All four. d adds that it reads as a
  "press/stop, not a carry … never wraps it", which is the intended reading exactly.
- **where it goes:** down onto the trestle/sawhorse, right end first. a and b independently measured
  the air gap (10–13 px) and read "not yet landed"; c read the beam as *resting on the sawhorse* and
  said so, which is conflict 2 below.

No reader mistook the carrier for the steadying hand, and none read the beam as already at its final
position on the ground. On the destination and on who steadies, all four agree with the drawing.

**On the first question the two shipped-frame readers both dissent, and their dissent is the most
important result in this document.** c: "the left man is drawn a hand-width below the thing he lifts …
a floating cupped hand". d: "Two hand-sized skin blobs … 20x14 px, flat-tone fill … no fingers or
wrist … the load looks unheld rather than heavy." Neither says *the wrong person* carries it; both say
the carrier's grip does not show. That is a defect in the drawing, not in the question, and both
readers who saw r21 found it while the one reader who saw r19 found a different defect on the same
body part. r22 rebuilt that grip; see `SELF-CHECK-r22.md`.

## Conflict 1 — reader c says the carrier's hands do not touch the beam. I measured: they do.

c: "the left man is drawn a hand-width below the thing he lifts … a floating cupped hand — the pale
corner sits *on top of* two disconnected brown blobs", with "gap 3 px minimum … filled by a dark rim
`85,78,63`".

c is **half right, and the half they get wrong matters**. The 3 px they measure is the ink contour,
not air. Test: for each of the 44 carrier-hand columns, is any *background* colour (wall `106,106,98`,
wall-shadow `83,83,76`, page `35,39,42`, floor `56,53,47`) or sleeve colour between the beam's lowest
beam-coloured row and the hand's top skin row?

| revision | columns | with background between | with sleeve between |
|---|---|---|---|
| r19 | 44 | **0** | 0 |
| r20 | 44 | **0** | 0 |
| r21 | 44 | **0** | 0 |

There is no air. The band is beam + ink in every column, in every revision. The hand is under the
beam, and c's "gap" is the drawn contour — which is exactly what a cel drawing uses to say an edge is
between two objects.

What c is **right** about is that the grip is unconvincing, and chasing it exposed a defect in my own
instrument: `ledger.py`'s `carrier hands` row returns the identical verdict on r19, r20 and r21, so it
never distinguished r19's two blobs from the fixed frames. The row that does separate them is now in
the probe: **sleeve visible in the notch between the hands**, r19 6/30 (FAIL) vs r20 21/30 and r21
30/30 (both PASS; the sleeve mass came down further in r21). I had
written in this slice's README that the occlusion cue was what r19 lacked; that was unproven, and the
text now says which row actually carries the claim.

## Conflict 2 — reader c says the beam touches the saddle. I measured: it does not.

c: "Low end settles on the plate (board bottom 181–183 vs plate top 182–184, ≤2 px)."

This was checked the direct way — is there **any** column in the trestle where the beam's lowest
beam-coloured row is 181–183 *and* the saddle's highest row is 182–184? Answer: **no column in the
whole frame**. The smallest beam-to-saddle gap anywhere in x 480–560 is **10 px** (at x=516: beam
bottom 181, saddle top 192). In the landing columns the sequence is: beam `208,199,175` to y≈180, an
ink edge `85,78,63`, then **10–12 rows** of wall-shadow `83,83,76`, an ink row `36,36,32` at y=191,
then saddle `110,106,95` from y=192. Beam-coloured pixels inside the gap: **0**.

So the beam is not on the saddle, and `ledger.py`'s third row measures exactly this. The likely cause
of c's numbers is that they took the beam's ink under-edge and the saddle's own ink outline for the
two surfaces, which puts those rows ~2 px apart in the dump while the surfaces are 11 px apart. This
is the one place where a reader's *fact* is wrong rather than a matter of interpretation — and it is
worth noting that c's *guess* ("the low end settles") is what a viewer would supply anyway, which is
the whole risk with this 11 px gap.

## Conflict 3 — reader c says the receiver's hand floats clear of the beam at x 508–516.

Measured: background appears above the hand at x ≥ 510 because that is **beside** the hand, where the
beam's top edge has already ended; between the skin and the beam at x 487–508 there is no background
row at all. The hand is in contact over its whole width; the "float" is to its right. This is the same
class of error as conflict 1 — a nearby background region read as a gap under the thing being tested.

## Conflict 4 — reader a and reader b disagree about who carries it

a reads the carrier correctly ("the weight is in the left man's arms and upper body"). b reads the
load as shared or inverted: "carried entirely by the right figure's one hand pressing down on it and
the left figure's two hands below its near edge", and adds the right figure's arm "is how you draw an
arm holding something down, not lifting it".

b is looking at r20, where the carrier's sleeve sat flush against the beam, so the left figure has no
visible arm doing any work. On that frame b's reading is fair. It is also the clearest evidence that
the r20 → r21 change was necessary: b could not see a person carrying the load because on that frame
there was nothing drawing one. It is not evidence that r21 shares the defect, and no reader who saw
r21 made that error.

## Conflict 5 — reader d says the receiver's hand floats at (496,114). I measured the rim: it is the beam's own edge.

d: "At about (496,114) the hand meets the plank's top edge with no drawn contact: a 2 px light rim
(7f705e, 9a9484) runs between skin bottom y113 and face top y116 … the right hand reads as floating
just above the board."

The pixels are as d describes. But that rim is **the beam's own top-edge bevel, and it runs the whole
length of the beam with or without a hand on it**. Measured on hand-free columns (row sequence above
the beam's topmost face row):

| column | rows immediately above the beam's face |
|---|---|
| 200 | `6a6a62, 58564f, 554e3f, b3ab98`, then `e0d6bc` |
| 230 | `6a6a62, 6a6a62, 4d4a40, 5b5547`, then `e0d6bc` |
| 300 | `6a6a62, 6a6a62, 4c483e, 635e50`, then `e0d6bc` |
| 400 | `6a6a62, 64645c, 554e3f, 979180`, then `e0d6bc` |
| 450 | `6a6a62, 57564e, 554e3f, aba591`, then `d0c7af` |

A dark line then a mid-light line, then the face — everywhere. Under the hand the same two tones appear
(`7f715e, 9a9484`), so the band between skin and face is the drawn edge, not air. The hand is on the
beam; the *cue* is thin, which is what d is really reporting, and it matches my own 1:1 reading
("the thinnest cue in the frame").

## Conflict 6 — reader d compares the receiver's row against the carrier's hands

d: "0 of 44 skin columns have skin above the plank's underside … that does not match `ledger.py`'s
16/25 cols cross, 83.4% above. Either that metric measures a different pair of edges, or the sign
convention slipped again."

It measures a different pair of edges: that sentence is the **receiver palm** row, whose box is
`B_HAND (470, 95, 520, 145)`. The 44 columns d measured are the **carrier hands** at x 167–227, and
the carrier row reports `under=44 on_face=0 in_air=0` — no column has beam both above and below the
skin, which is exactly d's finding. Re-checked directly: 44 carrier columns, 0 with no beam colour
above the skin. No sign slipped; d compared two different boxes. The suspicion was a reasonable one
to raise given r19's history, and it was worth the two minutes it took to rule out.

## What the readers changed in the picture — and what they did not

- The **carrier's arms** were rebuilt twice because of a and b (r19 → r20 raised the hands and the
  beam, r20 → r21 brought the sleeve down).
- Because c and d both say the carrier's hands are **flat patches with no fingers**, I tried a third
  change: widen the fill-only finger notches from 1.3 px to 2.0 px. It drove the notch-coloured pixel
  count from 5 to 51 — a clean-looking win — and at 10× the hands read as spiky lashes. **Reverted**,
  and recorded in `SELF-CHECK.md`; r21's bytes are unchanged.
- Nothing else in the frame was changed on their word. Their other complaints (the guiding hand as a
  mitt, the trestle's leg/saddle joint, no end face on the beam, one grain streak) are restated in
  `SELF-CHECK.md` as my own reading too, and left unfixed. Naming a defect is not fixing it.

So the honest score: the readers produced **one** fix (the arms, twice), **one** attempted fix that I
rejected on looking at it, and **four** factual claims that the pixels contradict. Their most useful
output was not any single claim but the convergent complaint about the carrier's hands, which is now
the top item in `SELF-CHECK.md`'s weak list and is still unfixed.

## Honest limits of this evidence

- Two readers of r21 (c, d), agreeing with each other on the carrier's hands and on the
  destination, and disagreeing on whether the beam has landed (c says yes, d says no — d is right).
  Two readers is not a sample; it is a pair of independent eyes, and the slice's claims about meaning
  rest on that pair plus my own 1:1 reading.
- c and d both had `crop.py` handed to them; a and b wrote their own probes. Both shipped-frame
  readers still produced confident facts the pixels contradict (c: the saddle contact; d: the receiver
  seam, and one box mix-up), so tooling was not what determined the quality of a read.
- Every reader was told the picture shows people handling something heavy. That framing primes "who
  bears it"; it does not say which figure does.
- Several *guesses* about intent are wrong about this scene (a: "taking it off a rack"; b: "the groove
  is the cut about to happen"; c: "the left man plus the trestle" carry it). They were not corrected
  in the frame, and are not counted as failures of the picture: a viewer supplying a story that fits
  the pixels has not been misled by the pixels.
