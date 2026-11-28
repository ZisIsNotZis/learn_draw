# Self-check of r22's hands, before any reader sees them

Shipped: `evidence/r22/artwork.png`, 700×470, 43252 bytes,
png sha256 `d42ab113b262d40285a13dacee4db126dccd1db1547b87e392ff84fb07346e0b`,
svg sha256 `52681ec265cb3354edfc87786f09270723ebc461e5eb4aa84ed8edd9a6ccdeb4`.

This is a NEW file, not an edit of `SELF-CHECK.md`. That file is my reading of **r21 written before the
r21 blind reads landed**, and rewriting it would destroy the only record of what I saw before I was
told. r21 is unchanged and still shipped in `evidence/`. What follows is the same kind of reading of
r22, made after the change.

Regenerate any crop with `probes/crop.py`; the two used here:

```bash
.venv/bin/python .scratch/3446-handoff/probes/crop.py \
    .scratch/3446-handoff/evidence/r22/artwork.png /tmp/h12.png 155 145 240 190 12   # the two hands
.venv/bin/python .scratch/3446-handoff/probes/crop.py \
    .scratch/3446-handoff/evidence/r22/artwork.png /tmp/c3.png   40 110 300 240 3    # the carry, 3x
```

## What changed, and why it took ten attempts

The defect was named by both blind readers on r21 and confirmed by the review: the carrier's hands
were two flat patches with no wrist and no fingers, so the first question — who bears the weight — was
answered by the trunk lean alone.

The fix is not a bigger hand. At 2.4 px/cm the beam presents only its FACE at the carrier's end, so a
fingertip drawn above the beam's lowest edge is never visible; every shape drawn *under* that edge is,
at this size, an outline — and an outline under a board reads as a patch no matter how many lobes it
has. I built and rejected nine versions on that measurement (notches in the silhouette closed up under
the 1.5 px ink; a separate wrist read as a second object; a plate with a thumb at the bottom corner
read as a claw; the versions and their crops are in `.scratch/3446-hands/`).

What worked is one form that CROSSES the beam's lower edge: a **thumb pad drawn in front of the beam's
face**, at depth 27.4 against the beam's 27.0, with the palm a plate at 26.5 behind it. The beam's ink
edge visibly stops at the thumb and resumes past it, and the beam then reads as resting on the hand.
That is the same occlusion rule the published slice paid fourteen revisions for, applied at the one
place this composition allows it.

## What I see at 1:1, 3x and 12x

- **1:1.** The pair reads as two hands gripping the beam's near edge from below, thumbs over it, with
  the sleeves behind them. It is not elegant — the thumbs are the size of a thumbnail each — but the
  grip is the first thing on that end of the beam, and the load no longer looks unheld.
- **3x.** Each hand is a wedge of palm under the beam with a rounded thumb over the edge and three
  shallow creases forward of it. The connection to the arm is clear: the sleeve comes down and the
  hand sits on the end of it.
- **12x.** The artifacts I can still see, and did not fix: the creases are 1 px and read as one soft
  diagonal rather than as fingers; each thumb's ink and the beam's ink make a doubled dark line where
  they meet; and the little finger's end is a blunt corner. At 1:1 none of these is visible — I am
  recording them because the next person will see them at 12x and wonder whether they were missed.

## The measured claims that changed

`probes/ledger.py` now emits two hand rows instead of one, because the old row could not tell a grip
from a patch: it only asked that no skin rise above the beam's fitted underside, and r21's patches
scored exactly as well as r22's hands (0 columns each). The old row's failure mode was the one the
review named — it was not a test of the thing its name claimed.

| row | r19 | r20 | r21 | **r22** |
|---|---|---|---|---|
| % of hand skin below the beam's underside (far / near) | 98.1 / 98.5 | 98.5 / 98.9 | 100 / 100 | **78.4 / 80.0** |
| columns where skin rises ≥ 2.5 px above it (far / near) | 0 / 0 | 0 / 0 | 0 / 0 | **7 / 6** |
| thumb deleted from r22 | — | — | — | **0 / 0 → FAIL** |
| a palm painted across the face (mutation) | — | — | — | 78.6 / 69.2 % ABOVE → FAIL |

The 78% is not a regression: r22's thumbs are in front of the beam, so by construction more of the
hand's skin sits above the fitted underside than r21's fully-hidden hands. The threshold (60% below,
3 crossing columns) is set from these numbers, and the two negative controls are what make it a test.

## What I did NOT verify

- **No blind reader has seen r22.** The two r21 reads stand as recorded in `READERS.md`; this frame
  answers their complaint by construction, not by their report. Until someone who is told nothing
  looks at it, "the hands now read as a grip" is my judgement plus a measurement, not a reader result.
- **One rasteriser.** All hashes are from this machine's librsvg-2/cairo build.
- **The 12x artifacts above** are recorded, not measured against a threshold.
