# .scratch/3446-handoff — a heavy thing leaving two hands for a support

One 700×470 cel picture, built the way the published slices are built: cel pieces, one depth each,
`vendor/vector_visibility` resolving what covers what, one SVG, one PNG through `librsvg`-2 → cairo.
No strokes, no clip paths, no paint order, no browser, no image read on the way in.

The brief: make a **new** composition in which a first look answers three questions — *who bears the
weight, who only steadies it, and where the object is going* — and then check whether it does, with one
reader who is told nothing.

**Where it stands, in one paragraph.** The picture rebuilds byte for byte and five measured claims
hold on its pixels (one command, below). Two readers who saw r21 without any context each named the
left figure as the one carrying it, the right one as steadying it and the trestle as the destination —
but both of them also said the carrier's hands read as flat patches and "the load looks unheld", and
one read the beam as already landed. **r22 rebuilds the hands** (thumb over the beam's lower edge,
palm beneath it) so the first answer rests on a grip rather than on posture alone. `READERS.md`
records the r21 disagreement in full, including four reader claims the pixels contradict. The r22
hands have **not been shown to a blind reader** — that is the open question, and the measurement
below is evidence that a grip is drawn, not that a stranger reads one.

**Entry — from the repository root, one command, no arguments:**

```bash
.venv/bin/python .scratch/3446-handoff/verify.py
```

It rebuilds the shipped frame twice (in place, and in a clean room holding only `build-handoff.py`,
`handoff/` and `vendor/`), checks every revision's report against its own bytes, and runs a negative
control in which the rasteriser is genuinely absent and the build **must** fail. `REPRODUCTION
VERIFIED` / exit 0 only when all of that holds.

A green `verify.py` says the bytes are real. It says **nothing** about whether the picture means what
this slice claims, so the claim has its own command, measured on the shipped PNG rather than on the
source's arithmetic:

```bash
.venv/bin/python .scratch/3446-handoff/probes/ledger.py .scratch/3446-handoff/evidence/r22
```

The numbers below were printed by that command on the shipped `r22` (png
`d42ab113b262d40285a13dacee4db126dccd1db1547b87e392ff84fb07346e0b`); re-run it rather than trusting
the paste.

The hand rows were rebuilt for r22, after both blind readers of r21 and an independent review said
the carrier's hands read as flat patches. The shape is new (a palm plate under the beam plus a thumb
pad drawn in front of its lower edge, `handoff/handoff_grip.py`), and so is the measurement: the old
row asked only that no skin rise above the beam's underside, which r21's two patches satisfied
exactly as well as a hand that grips (both scored 0 columns). The two rows now measure the two things
a grip is made of, per hand:

  * **below** — the share of the hand's skin under the fitted underside; a palm belongs beneath the
    load. A palm painted ACROSS the face keeps 69-79% of its skin above that line (measured on a
    mutated build), so 60% below is the threshold.
  * **cross** — columns where the skin rises at least 2.5 px above the underside: the thumb hooked
    over the edge. r19/r20/r21 score 0 (their tallest 1.2-2.0 px is antialias on a hand wholly
    below the edge); r22 scores 7 and 6. Deleting r22's thumbs drops both to 0, which is how I know
    the row can fail.

`carrier sleeve` is unchanged and still catches the r19 failure (two blobs with no arm between them)
that the hand rows cannot see: r19 6/30 columns, r22 30/30.

```
evidence/r22/artwork.png
  PASS  carrier far hand 78.4% of the skin is BELOW the beam's fitted underside (80 px below, 22
                        above); skin crosses the edge in 7 columns (the thumb over it); bbox
                        \(167, 157, 186, 173\) -> the beam rests ON the hand
  PASS  carrier near hand 80.0% BELOW it (76 px below, 19 above); crossing in 6 columns; bbox
                        \(208, 160, 226, 175\)
  PASS  carrier sleeve  notch x185..215: sleeve visible under the beam in 30/30 columns, first
                        sleeve row +4.0 below the beam's lowest row -> the hands hang off an ARM
  PASS  receiver palm   beam's top edge outside the hand y=109.5 (from 20 columns); hand's lowest
                        skin y=115 -> edge interrupted, skin reaches 5.5 px (2.29 cm) past it;
                        83.4% of palm px above that row, 16/25 columns cross it
  PASS  saddle gap      35 columns: 10..24 px (median 11.0, 4.58 cm) between the beam's underside
                        and the saddle; beam colour inside the gap 0.0 px: AIR, not landed
```

Run both. `verify.py` alone would certify a picture nobody looked at; `ledger.py` alone would not say
the picture can be rebuilt.

## The scene

A 150 cm beam is coming down onto a trestle. Its left end is against the carrier's chest with both his
forearms under it; its right end is 11 px above the saddle, and the second person stands behind that
end with one palm on the beam's top edge, guiding it down. Two lines of timber stand up the left, a grey
wall behind, a dark floor strip at the bottom.

The three answers, as the drawing intends them:

| question | the number that carries it | value |
|---|---|---|
| who bears it | A's trunk lean, off vertical, measured toward the load (negative = shoulders behind the hips) | **−16.0°** |
| who only steadies | B's trunk lean (upright, the negative control: `B_NECK` is derived from `B_BEND`, so the guard on it can fail) | **0.0°** |
| where it goes | beam underside above the saddle, saddle under the beam's own end | **4.0 cm of geometry / 11 px measured on the pixels**, 0.2 cm off-axis |

The build **refuses to write a PNG** if any of those numbers turns false, so the picture cannot quietly
drift away from its description. That guard is the reason `build-report.json` is worth reading: it is
computed from the same joints the drawing is built from, and `checks.py` states, per number, what would
have to be true of the picture for the number to be a lie.

The saddle row is the one place where geometry and pixels disagree and the picture is the better
witness: the joints put the gap at 4.0 cm (9.6 px), while `ledger.py` measures 11 px between the
beam's lowest beam-coloured row and the saddle's highest row, because the beam's own dark under-
contour is not beam-coloured. Both are reported; neither is quietly rounded to the other.

The sign in the lean is not decoration. r19 shipped `+9.0` under a field whose sense was inverted, so a
carrier leaning *into* the beam passed a guard that only asked for magnitude; `checks.py` now encodes
the direction in the field name and the guard asks for a negative value. That is why the number in this
table (−16.0) looks nothing like the one r19's report carries (+9.0).

## What is in here

| path | what it is |
|---|---|
| `build-handoff.py` | the whole build: `--out DIR` writes `artwork.svg`, `artwork.png`, `build-report.json` |
| `handoff/` | `world.py` (every geometric constant), `cel.py` (the depth engine's interface), the figure and prop modules, `checks.py` (the three questions as numbers) |
| `vendor/` | byte-identical copies of `vector_visibility.py` and `limb.py`; hashes in `vendor/PROVENANCE.md` |
| `verify.py` | the entry point above |
| `probes/ledger.py` | the three questions, measured on the emitted pixels (five rows: far hand, near hand, sleeve, receiver palm, saddle gap) |
| `probes/crop.py` | crop + NEAREST magnifier with optional grid, for looking at a hand |
| `evidence/r19/`, `r20/`, `r21/`, `r22/` | every revision, each with its build report. **`r22/` is the shipped frame** (r21 plus the rebuilt hands); `r19/`, `r20/` and `r21/` are kept because the blind reads were made on them and because the hand rows are calibrated against them. |
| `SELF-CHECK.md` | my own 1:1 reading of **r21**, written before the r21 blind reads existed. The magnified crops it cites were working files and are not shipped; the command to regenerate any of them is at the top of that file. |
| `SELF-CHECK-r19.md` | the same reading of r19, unchanged; kept because it is what reader a was compared against |
| `READERS.md` | the blind reads (a on r19, b on r20, c on the shipped r21), the four conflicts between them and my measurements, and which of their points I acted on |
| `REUSE.md` | which parts of the published slices are reused, which were rebuilt, and why |

## Honest limits

- **This is one frame from one method.** The depth engine is the published one, unmodified; the figures
  and props are new. Reuse is documented in `REUSE.md`, not implied.
- **The camera is level with the beam.** A palm drawn "on the top face" therefore has no visible top
  surface to rest on; it is drawn in front of the beam's near face with its mass above the beam's top
  edge and its fingertips crossing it. That is a compromise, and `ledger.py` measures the compromise
  rather than the intention: the contact is **5.5 px** deep on the shipped r21 (2.0 px on r19). It
  reads, but it is the thinnest cue in the frame.
- **The beam's centre of mass is 61.9 cm outside the carrier's stance.** He grips it only 6–23 cm from
  his own end (`A_HAND_X 54, 71` against `BEAM_LEFT 48`), so nearly the whole 150 cm is cantilevered
  past him — a heavy, awkward carry. The picture answers that with the lean, the chest contact and the
  grip rather than with the feet. The number is in the report instead of being hidden.
- `ledger.py`'s masks key on exact hexes. A palette change makes it fail loudly rather than pass
  quietly, which is the right failure, but it does mean the probe and the swatches must move together.
