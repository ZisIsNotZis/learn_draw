# #3279 — protocol, written before any image exists

Assignment (2026-11-26): deliver **one original picture whose pose, spatial relation and story read on
their own** and, separately, **a small comparison on another subject** that shows whether the same
drawing skill transfers. Whole image first, local detail after. Offline rebuild ships with the result.

## What is frozen now

- **Plate 1 (the picture):** *"Unloading"* — a standing figure on a raised ledge/pier, lowering a box
  onto a hand-cart already on the lower ground; a second person at the cart receiving it, hands up
  under the box. Front leg on the ledge edge, back foot behind, torso over the lower foot, the box
  pulled toward the near hip. Background: lamp-lit quay wall, water beyond.
- **Plate 2 (the transfer comparison):** *"The ledge"* — the **same builder**, same camera, same
  projection, same depth engine, same material ramps, one figure **reaching while seated** for a
  ledger on a side ledge, nothing from plate 1 re-typed. The subject changes (seated, not standing;
  small object, not a crate; no second figure), the declared vocabulary and the joint-chain solver do
  not.
- **One image per plate.** No second version, no parameter sweep to force a pass.

## The acceptance line for each plate (decidable by looking at the 1:1 PNG)

Plate 1, read in this order:
1. **Pose** — one boundary, one person: head, shoulders, torso, both legs and both feet are continuous;
   the figure is *standing with weight on the lower foot* and the far leg trails on the ledge.
2. **Spatial relation** — three distances read separately: box→hand, hand→cart, and figure→second
   person. No two of the three may merge into one touching blob; the receiver must not look like part
   of the sender.
3. **Story** — with no caption, a fresh reader says who is giving and who is receiving and what the
   object is *before* naming any detail. If the sentence is "a person and a box", that is a fail.
4. **Whole before local** — judged on the full frame; local crops only to explain a named failure.

Plate 2:
1. Same pose vocabulary reads (seated reach, weight on seat, hand on the ledge surface);
2. The same three-layer build (declared parts → computed depth → one visible drawing) is used, and the
   solver's numbers are *computed*, not copied from plate 1.

## Evidence that ships with them

- `build.py` reproducible: two runs byte-identical (`sha256` printed, plus a second-run compare).
- A depth check: every visible face comes from `vector_visibility.visible_regions`, no paint order and
  no authored cut (grep-able: the file never names a `z:`/layer order).
- The ordinary entry: `scripts/draw check plate1.png --outdir …` with no `--ref` (reference-free
  stage) exits 0 and writes the 1:1 draft; that receipt is quoted, not claimed.
- A fresh-context reader writes the sentence it sees; the sentence is recorded verbatim whether it
  passes or fails.

## Failure policy

Collected as failure: a term that fails is written down with the measurement that shows where (which
outline pixel, which distance), and the plate is left as it was. The one thing a failure licenses is
*changing the drawing* — not moving the term, not adding a second image to average over.

## Build order (added 2026-11-26, still before any image exists)

1. `limb.py` — the one shared module both plates import: projection/camera, `Mesh` (`tri/quad/wrap/loft/tube/box`),
   the three-zone light bisection, the material ramps, `visible_regions` serialization, the cosine-rule
   two-bone solver and the rsvg raster. Plate files supply only vocabulary and relations.
2. `plate1.py` renders; look at the whole 1:1 frame against the line above *before* touching any local detail.
3. Only after plate 1 is looked at: `plate2.py`, then the fresh reader, then `scripts/draw check`.

## Where the build stands (2026-11-26, end of the builder step)

(Entry point, superseding the old `py.sh` line: `./build.sh` in this directory rebuilds from an
ordinary checkout, `./build.sh --verify` also runs the receipts and exits non-zero on any mismatch.)

`limb.py` is shared, probed green and frozen in structure: `project` (ortho, `TURN=42°`, `FLOOR=373`,
`ORIGIN=326`), `Mesh.tri/quad/wrap/loft/tube/box`, three-zone beam bisection (`strip_value`,
`bisect_face`, LOW 70 / HIGH 208), ramps `SKIN/SMOCK/BREECHES/WOOD/CRATE/LEDGER/IRON`, cosine-rule
`two_bone_elbow`, `svg_page` over `visible_regions`, `raster`, `write_plate`.
Probe: 60 faces -> 11.4 k SVG -> PNG. Two lessons that cost time: a 2-D (u, v) axis cannot enter
`ring()` (it builds 3-D points, so `loft` passes `UX/VX`), and the elbow's pole fallback must be 3-D
(`HX`). No image of either plate exists yet; no term has been judged.

## Camera tilt (probed 2026-11-26)

A pure side view gave horizontal surfaces (pier top, cart bed, crate lid) zero screen area, so a person
could not be seen *standing on* anything. `TILT = .30` (screen y gets `-TILT*v`, depth unchanged) and the
back-face cull adds `n1*TILT`. Stacked slabs that share a footprint and an exact band (`probe3.png`) close
with no crack in both materials; the crack seen in `probe2.png` was a real height mismatch, not a bug.
