# 3283 — protocol, written before any image exists in this slice

Assignment (2026-11-27): *make an original seated drawing — subject, dress and composition designed
independently — in which the waist, the legs and the support from the seat are readable straight off the
picture; use one short comparison to show the method I chose actually helped that.* W3/W4 stay as local
method evidence. The paused milestone stays paused (R1a, R1b, R2–R4 untouched by this slice).

## What is frozen now, and what is explicitly not copied from #3279

- The picture: **"Threading the needle"** — one seated woman on a plain wooden stool, working at a
  hand-crank sewing machine whose stand she has pushed back with one foot. Landscape frame.
- **Nothing of #3279 is reused.** #3279's composition (standing, pier, crate, hand-cart, second
  figure; a ledger on a ledge) and its subject are not this one's. What this slice *does* inherit is
  the method, as published code in the baseline: the depth engine `scripts/vector_visibility.py` and
  `Mesh`/loft/taper/ring vocabulary (`limb.py`, unchanged, read-only, sha recorded). Any authoring
  code here is new: `seated/world.py`, `seated/bones.py`, `seated/stage.py`, `seated/palette.py`.
- One image per round. No parameter sweep to make a term pass; a failed term changes the drawing.

## The acceptance line, decidable by looking at the 1:1 PNG, in this order

1. **One body, one weight.** Head, neck, torso, hip, both legs and both feet form one continuous
   silhouette. The mass sits **on** the stool: the seat surface is visible on both sides of the hip,
   the buttock/thigh boundary is an actual y-hinge (thigh horizontal, trunk vertical), and no
   grain of light or edge can be read as a second, vertical body standing behind the cloth.
2. **A knee, not a hem.** At least one knee points clearly forward with its own lit crest; the calf
   falls behind it; the shin is visible between thigh and foot. The lap is a horizontal plane whose
   front edge is nearer the camera than the waist.
3. **Foot support.** The near foot is flat on the floor with a contact shadow; the far foot is on the
   machine's foot-plate, and the plate's own edge shows that it rests on it.
4. **The support never floats.** Stool legs and machine stand each meet the floor with a contact
   shadow; nothing in the figure's lower half ends in open air, and the stool's seat is not hidden by
   the skirt below the hip line.
5. **The work relation.** The hands are on the work (one at the cloth under the presser foot, one
   turning the wheel or catching the cloth), and both are recognisably hands at 1:1 — a hand is a
   pad with a thumb, not a tube end.
6. **Story without a caption.** A fresh reader, asked what the person is doing, names *sitting* and
   something in the sewing-house/tailor family after the pose terms above, before naming any detail.
7. **Whole before local.** Judged on the whole frame at 1:1 first; crops only explain a named failure.

Failure policy: a failed term is written down with the pixel/measurement that shows where, and the
drawing changes. Terms are not moved after the fact.

## The evidence that ships

- `build.py` — writes the SVG from the parts; **twice byte-identical**, and rebuilds with the raster
  step absent. No image input anywhere (grep-able).
- `verify.py` — read-only acceptance: shipped SVG/PNG exist, rebuild is byte-identical to shipped,
  every visible face came from `visible_regions` in the SVG, no authored paint order (`z:`, layer,
  clip on a paint), and the printed contact measurements are re-derived from the drawing's own
  numbers (foot on floor, foot on plate, hand on seat) with a non-negative gap.
- The short comparison, one answer: **the W4 lap lesson against a v0 taken before applying it**
  (`v0/` is built from the same bones with the two W4 rules switched OFF; the only difference is
  those two rules). Read both at 1:1 and record what changed and by how much.
