# What is reused from the published slices, what was rebuilt, and why

Two published slices were available: `.scratch/3369-haul` (the stair carry, r15, commit `3bd4f60`) and
the earlier `.scratch/3279-original` / `scripts/` engines. This slice reuses the *engine*, not the
subject: none of the stair, doorway or slab geometry is copied. Everything in `handoff/world.py`,
`carrier.py`, `receiver.py`, `props.py` and `handoff_grip.py` is new to this picture.

Verified 2026-11-28 by `sha256sum` against the files named in the right-hand column.

## Byte-identical copies (`vendor/`)

| file here | sha256 | identical copy at |
|---|---|---|
| `vector_visibility.py` | `fa4c31acf8ffc622352d1feb192e4adddc7931be9cdfc046fda70b1f4d23d3fa` | `scripts/vector_visibility.py` and `.scratch/3369-haul/vendor/vector_visibility.py` |
| `limb.py` | `6cc0aebe0675dca1be6eab73af2a8345562076114cb5d6f891473ef994fc58d6` | `.scratch/3369-haul/vendor/limb.py` |

Neither was edited. `limb.py` is what turns the SVG into a PNG through librsvg-2 → cairo; it is the
reason this slice can say "the PNG is a function of the SVG" and mean bytes rather than resemblance.

## Ported, with named changes (`handoff/`)

| file | source | change |
|---|---|---|
| `cel.py` | `.scratch/3369-haul/haul/cel.py` | the world module is imported directly instead of passed; `rect()` added; comments rewritten. **No logic change** — the miter clamp in `grow()` (`3 * px`) and the `out = list(left)` aliasing fix in `taper()` are carried verbatim, because both were silent defects that a retype would reintroduce. |
| `figure.py` | `.scratch/3369-haul/haul/figure.py` (the helper half only) | kept `_chan`, `ink`, `shade`, `toward`, `elbow`; dropped every pose and colour of the stair scene. `_chan` is the clamp that stops a brightened channel from making a nine-digit hex that librsvg renders black. |
| `swatch.py` | value rule from `.scratch/3369-haul/haul/swatch.py` | the *rule* is reused (load lightest, people keyed dark at neighbouring values, walls mid, floor darkest), all hexes are new for this scene. |

The published engine's own docstrings say what each fix cost (`grow`: a 600 px streak from a 0.6 cm
finger; `taper`: a 10.1 px spike at the load's end). Those notes are kept in short form at the fix, so
the next rewrite meets the reason before it meets the bug.

## Written fresh

`world.py` every geometric constant, `carrier.py`, `receiver.py`, `props.py`, `handoff_grip.py`,
`checks.py` (the three questions as numbers, and the sentences that make the build refuse a PNG),
`build-handoff.py`, `verify.py`, `probes/ledger.py`, `probes/crop.py`.

## The one published lesson this slice exists to test

The stair slice's most expensive finding was that **contact is drawn by occlusion, not by colour
residue**: a hand painted in load colour beside a load reads as pasted on. This slice turns that into
depth inequalities per hand, asserted by the build (`*_hand_clear_of_side_band > 0`,
`*_hand_behind_near_face > 0`), which r19 did not have and r21 does.

The inequalities are necessary, not sufficient: measured afterwards, the beam's lower contour crosses
the forearm in ALL THREE revisions, so the occlusion alone never separated them. What did is the
visible arm between the hands. The inequalities keep a hand from covering the beam outright; they do
not on their own make a grip read.

What the pixels actually show, measured rather than assumed:

- the beam's lower contour crosses the forearm and the skin hangs below it in all three revisions, so
  that cue alone does **not** separate them;
- what separates r19 is that no arm is visible between the two hands — 6/30 notch columns against
  21/30 in r20 and 30/30 in r21 (`probes/ledger.py`, row `carrier sleeve`);
- r20 fixed the arm but the sleeve sat flush against the beam, and one blind reader still read the
  hands as in front of the board; r21 brings the sleeve mass down so the hands visibly hang off it.

That last step is a judgement about a picture, not a number, and it is recorded as such.

## What r22 added to the rule, and what it cost

The occlusion rule turns out to need a **form that crosses the contour**, and at this scale (2.4
px/cm, a 30 cm-deep beam) the only one available under a load seen edge-on is a thumb over its near
face. Nine shapes drawn wholly below the beam's lower edge — lobes, valleys, wrist wedges, plates —
all rendered as patches, because the beam's face hides every point above its edge and the 1.5 px ink
closes any valley narrower than ~6 px. The working form is a palm plate BEHIND the near face plus a
thumb pad IN FRONT of it, and the measurement follows: `probes/ledger.py` now reports, per hand, the
share of skin below the fitted underside (a palm belongs under the load) and the columns where skin
rises above it (the thumb over the edge). One row could not express both, and the old single row
passed r21's patches exactly as readily as r22's grip — that is the failure to carry forward: **a
row whose name says 'grip' must contain a measurement a non-grip can fail.**
