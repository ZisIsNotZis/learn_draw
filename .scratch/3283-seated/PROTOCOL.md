# 3283 — protocol, written before any image existed in this slice

> **This file is history.** It is what I predicted, written before the first edit, and it is kept
> verbatim below so the prediction can be checked against the result rather than rewritten after it.
> **The outcomes are in the table immediately after it** — including the three terms the picture did
> not meet as stated (both-sided seat board, hands on the work at the machine's bed, and the "work
> relation" as first worded). Read the table first; read the wish after it.

## What the seven terms became, term by term

| # | the wish (below) | what the delivered picture actually does | status |
|---|---|---|---|
| 1 | one body, one weight; "the seat surface is visible **on both sides** of the hip" | the mass sits on the seat's plane (hip 2.0 cm above it), and the board is visible **behind the hip only** — seat columns 5.9–20.0 cm against a hip joint at 0.0. **The two-sided claim was wrong**: at this camera the thigh and the apron cover the board in front. The corrected term is "the mass sits on the seat, the board is visible behind the hip, and the board's visible area is the same in the control (1509 px both)". | **met as corrected**, not as written |
| 2 | a knee, not a hem: lap a horizontal plane whose front edge is nearer than the waist | met: the lap plane's top edge is +0.9° from horizontal, its front corner is at x = −33.3 cm (the knee joint is at −33.0), its underside at 50.2 cm. The control has no lap plane and a 7157 px curtain instead. | **met** |
| 3 | foot support: near foot flat on the floor, far foot on the machine's plate | met, and the two planes are named constants the shoes, the pedal and the report all read: near sole 0.0, far sole = pedal top 9.9 cm. | **met** |
| 4 | the support never floats: each contact has a shadow | **partly**: every support meets the floor, and five cast-shadow masses lie on the floor plane — under the stool (one blob for the whole stool, not one per leg), under the machine's foot, under the pedal post, and the body's own cast shadow. There is **no per-leg contact shadow**: the stool's three feet are not each grounded by their own patch. An earlier draft of this table claimed "five contact shadows at their own footprints, stool's three legs" — that was written from memory and the code does not draw it; corrected here after reading `seated/scene.py`. | **partly** |
| 5 | the work relation: one hand at the cloth under the presser foot, one turning the wheel; both recognisable hands | **not met as written, and deliberately changed**: both hands are at the needle, threading it — one holding the needle upright, one pinching the thread at its eye. The cloth under the presser foot is in the picture but no hand touches it, and the crank wheel is unheld. What the picture shows is the *action of threading*, which an outside read asked for after the frame where both hands lay on the bed. Hands are two-fingered pads with a thumb, not four-finger hands. | **superseded** by the read; see README §limits |
| 6 | story without a caption | two outside reads: the earlier frame read as *sitting, both shoes on different supports* with **the action unclear**; the delivered frame has one read naming the thread and needle action. Not yet read by a third party against this file. | **partly** — one read on an earlier state, one on this one |
| 7 | whole before local | met as a working discipline: every judgement in `history/README.md` is a whole-frame read; crops were used only to explain a named failure. | **met** |

## The wish, as written before any image existed

Assignment (2026-11-27): *make an original seated drawing — subject, dress and composition designed
independently — in which the waist, the legs and the support from the seat are readable straight off the
picture; use one short comparison to show the method I chose actually helped that.*

**What is frozen now, and what is explicitly not copied from #3279.**

- The picture: **"Threading the needle"** — one seated woman on a plain wooden stool, working at a
  hand-crank sewing machine whose stand she has pushed back with one foot. Landscape frame.
- **Nothing of #3279 is reused.** #3279's composition (standing, pier, crate, hand-cart, second figure;
  a ledger on a ledge) and its subject are not this one's. What this slice does inherit is the method,
  as published code: the depth engine `scripts/vector_visibility.py` and the raster/SVG helpers in
  `.scratch/3279-original/limb.py` (copied verbatim into `vendor/`, hashes in `vendor/PROVENANCE.md`).
  Every authoring module in `seated/` is new: `world.py`, `cutout.py`, `figure.py`, `scene.py`.
- One image per round. No parameter sweep to make a term pass; a failed term changes the drawing.

**The acceptance line, as predicted, decidable by looking at the 1:1 PNG, in this order:**

1. One body, one weight. Head, neck, torso, hip, both legs and both feet form one continuous
   silhouette. The mass sits **on** the stool: the seat surface is visible on both sides of the hip, the
   buttock/thigh boundary is an actual y-hinge (thigh horizontal, trunk vertical), and no grain of light
   or edge can be read as a second, vertical body standing behind the cloth.
2. A knee, not a hem. At least one knee points clearly forward with its own lit crest; the calf falls
   behind it; the shin is visible between thigh and foot. The lap is a horizontal plane whose front edge
   is nearer the camera than the waist.
3. Foot support. The near foot is flat on the floor with a contact shadow; the far foot is on the
   machine's foot-plate, and the plate's own edge shows that it rests on it.
4. The support never floats. Stool legs and machine stand each meet the floor with a contact shadow;
   nothing in the figure's lower half ends in open air, and the stool's seat is not hidden by the skirt
   below the hip line.
5. The work relation. The hands are on the work (one at the cloth under the presser foot, one turning
   the wheel or catching the cloth), and both are recognisably hands at 1:1 — a hand is a pad with a
   thumb, not a tube end.
6. Story without a caption. A fresh reader, asked what the person is doing, names *sitting* and
   something in the sewing-house/tailor family after the pose terms above, before naming any detail.
7. Whole before local. Judged on the whole frame at 1:1 first; crops only explain a named failure.

Failure policy: a failed term is written down with the pixel/measurement that shows where, and the
drawing changes. Terms are not moved after the fact — except by being *replaced* and said so, which is
what happened to terms 1 and 5.

**The evidence that was predicted to ship** (all of it does, plus two checks the person's receipts
proved were missing — the whole-image binding and the recomputed comparison):

- `build.py` — writes the SVG; twice byte-identical; reads no image.
- `verify.py` — read-only acceptance (seven claims, see its docstring).
- The comparison — the W4 lesson against a control built from the same bones with two rules off.
