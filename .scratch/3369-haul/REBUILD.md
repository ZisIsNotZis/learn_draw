# REBUILD

The delivered frame is **`evidence/r13/`** — SVG `7eb79cb6…`, PNG `07fe8dfc…`, 58,019 B,
640×700, 85 pieces, 2,101 faces, 123 visible depth-resolved paths, no strokes, no clip, no paint
order. `verify.py` picks the highest `evidence/rN` on its own, so this line is the only place the
delivered revision is written down; if it is stale the check still tests the right file, but the
reader is pointed at the wrong one.

## The revisions, and which one is which

| dir | SVG | PNG | PNG bytes | faces | paths | what it was |
|---|---|---|---|---|---|---|
| `r0` | `442a60e6…` | `c7738894…` | 54,803 | 2,790 | 135 | first build; three cold reads on it |
| `r1` | `544790ff…` | `54f2e880…` | 54,090 | 2,534 | 128 | answered r0's reads: dropped both far hands, reseated collars |
| `r2` | `ff2131cb…` | `268b6967…` | 53,423 | 2,543 | 128 | `tube.limb()` (fillet the spine, then offset) — killed the sleeve "cape" |
| `r3` | `c0baa4a8…` | `fe43001e…` | 53,344 | 2,634 | 127 | knee joints, lean-back, sag, pinched/bulged width, surface-frame stripes |
| `r4` | `724e1eb9…` | `7a50d680…` | 55,985 | 2,686 | 128 | visible side band on the slab (thickness) — the r4 round of cold reads |
| `r5` | `2a608f34…` | `9aed4261…` | 55,945 | 2,690 | 129 | the landing's mass (r4 readers' one structural finding) |
| `r6` | `6f02990f…` | `397ea372…` | 56,043 | 2,080 | 119 | grip rewritten as one shared hook (`parts_grip`), arms solved to the solved wrist |
| `r7` | `4d5fc487…` | `b3ab5908…` | 57,115 | 2,050 | 117 | hand datums from `world.contour()`; droop windowed between the grips; newel moved clear of B |
| `r8` | `380cab33…` | `f8af0c65…` | 56,966 | 2,056 | 118 | `TIP_BANDS` 1.55 → 1.02: no fingertip over bare background |
| `r9` | `83132d34…` | `006b8845…` | 55,596 | 2,051 | 119 | `SAG` 12 → 15 cm; B's hip 8 cm toward the load so the trunk actually counter-leans |
| `r10` | `4f96ff73…` | `36b90363…` | 57,803 | 2,295 | 125 | hand rebuilt as one lobed outline with a narrowing wrist (its fingers had been drawn at 0.0 px² visible); B's brace deepened; the load's wall shadow added. **Frozen retroactively**: this is the exact build readers t and u judged on 03:2x |
| `r11` | `478cafaf…` | `34dad264…` | 58,641 | 2,102 | 123 | three finger lobes in the silhouette plus a per-carrier ground shadow; A's shoulder and knee nudged. Readers x and y judged these bytes |
| `r12` | `b34ded37…` | `88938ca9…` | 58,273 | 2,101 | 123 | **A braces** (trunk lean −0.5 → −8.5°, forearm chain unchanged, hand unmoved); **B's knuckles at mid-band** so the pale notch between the lobes shows. Two more cues were built, measured against the band, and reverted — see the note below |
| `r13` | `7eb79cb6…` | `07fe8dfc…` | 58,019 | 2,097 | 123 | **the palm reaches its documented width** (`wrist_p` 0.45 → 0.95 of `wide`: 24.7 → ~34 px along the slab); **window sill 1.55 → 1.16** (it rendered #b6b8b6, the frame's second-brightest value, under A's fist); **rail #3c3a36 → #2f2c27** (three units off the riser, so it vanished into it) |

Only **r13** is reproduced by this tree's source. Every earlier revision is kept because cold reads
quote its coordinates, and each one is still checked for internal self-consistency (its
`build-report.json` must agree with its own two files), so a stale report cannot hide behind a newer
build. That is a real limit of this slice: there is one buildable source, not thirteen.

**r10 and r11 were built in `study/look/` and were not frozen when their reads came back.** That was a
traceability defect: a cold read whose PNG is not in the repository cannot be re-derived, only believed.
Both are frozen here with their own reports, so `verify.py` now re-checks them like any other revision.
## Run it

From the repository root (`/mnt/d/vibe/learn_draw`):

```bash
.venv/bin/python .scratch/3369-haul/build-haul.py --out /tmp/haul-rebuild
```

Or from inside this directory. The venv is at the **repository root**, two levels up:

```bash
cd .scratch/3369-haul
../../.venv/bin/python build-haul.py --out /tmp/haul-rebuild
```

**Needs:** `.venv/` at the repo root (numpy, and `limb.raster`'s librsvg-2 via cairo for the PNG).
**Does not need:** a browser, a network, any image file — the build reads no image
(`"reads_images": false` in the report).
**Writes:** `artwork.svg`, `artwork.png`, `build-report.json` into `--out`, and nothing inside this
directory.

## The check, in one command

```bash
.venv/bin/python .scratch/3369-haul/verify.py
```

Three runs, three exit conditions:

1. **in place** — build into a temporary directory from this tree; SVG and PNG must match the latest
   `evidence/rN/` byte for byte;
2. **clean room** — copy only `build-haul.py`, `haul/` and `vendor/` into an empty directory and build
   there; the same two files must match. The script also fails if `evidence/` ends up in the clean
   room, so a pass cannot come from the shipped files;
3. **no rasteriser** — `HAUL_FORCE_NO_RASTERISER=1` must make the build exit non-zero **and** write no
   PNG. A check that cannot fail is not a check.

It exits 0 only when all three hold, and also fails if any revision's `build-report.json` disagrees
with its own shipped files.

**This is the fixed entry.** The first version hard-coded `evidence/r0` and was never updated when the
source advanced, so it reported four `MISMATCH` lines and exit 1 on a tree that was in fact correct.
Anyone who ran it before that fix got a false failure — not a false pass. `verify.py` now picks the
highest `evidence/rN` and fails if that revision does not match.

## Evidence that it reproduces

Last run on this machine, 2026-11-28:
```
revisions r0, r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13; reproducing r13
shipped svg 7eb79cb6b7ab5b698703597f662b6f51553164ef2cab8fbf623bd7b063237711
shipped png 07fe8dfc7d9e1123da8ab503db2633942351e274c2f0cb5d1c46baf4b3414439
[1] in place       exit 0
    artwork.svg  MATCH
    artwork.png  MATCH
[2] clean room     exit 0
    artwork.svg  MATCH
    artwork.png  MATCH
[3] no rasteriser  exit 1 (must be non-zero)
REPRODUCTION VERIFIED  r13  svg 7eb79cb6b7ab…  png 07fe8dfc7d9e…
```

- PNG `07fe8dfc…`, 58,019 B, rendered by `limb.raster` = librsvg-2 → cairo. **No browser involved.**
- The same SVG through a different rasteriser (Skia, a browser) will not be byte-identical. That is a
  project-wide fact about PNG rasterisation, not a defect of this picture.
- Earlier revisions are not rewritten by later ones: `evidence/r0/` still hashes `442a60e6…` /
  `c7738894…`.

## The vendored pair

| file | sha256 | identical copy at |
|---|---|---|
| `vendor/vector_visibility.py` | `fa4c31ac…` | `<repo>/scripts/vector_visibility.py` |
| `vendor/limb.py` | `6cc0aebe…` | `<repo>/.scratch/3279-original/limb.py` |
Every grip is a computed number, not prose. In `evidence/r13/`:

| field | value | why it is there |
|---|---|---|
| `load_thickness_cm` | 24.17 | below ~20 cm the slab's proportion is a plank's (see `NOTES.md`) |
| `load_length_cm` / thickness | 6.09 | r0 measured 8.42 — that is why no cold reader could name it |
| `hand_span_cm` | 122.31 | the two near hands, the only things in front of the load |
| `a_hand_off_top_end_cm` | 9.23 | A's hand sits 9.2 cm in from the top end, on the drawn edge |
| `b_hand_inboard_of_end_cm` | 15.69 | B's near hand is 15.7 cm inboard — moved out from 26.0 in r3 |
| `sag_below_grip_chord_px` | 42.3 | the spine's droop at mid-span, measured against its own chord |
| `a_trunk_lean_deg` / `b_trunk_lean_deg` | -8.5 / -7.5 | hip→neck from vertical; negative = hips forward under the load. A was -0.5 through r11 and now carries a counter-lean as deep as B's |
| `a_hand_across_edge_cm` / `b_…` | -4.85 .. 4.32 | the hand spans the slab's DRAWN edge: 4.85 cm up the face, 4.32 cm past it. `build-haul.py` refuses to write a report unless the sign changes at both grips |
| `riser_cm` / `tread_cm` | 18 / 26 | the flight; both boots of B on the lowest tread |
| `head_px` | 46.8 | the head's drawn height; below ~35 px a face stops reading |

If a hand drifts off the slab, the gap appears here as a distance before it is visible in the PNG.
It does **not** guarantee that a hand *reads* as gripping. That is why the number that matters this
round is measured on the PNG, not in the report:

| rev | columns with side-band colour visible **below** the hand |
|---|---|
| `r9` | A 10/18 (55%) · B 11/29 (37%) |
| `r11` | A 11/17 (64%) · B 14/26 (53%) |
| `r12` | A 11/17 (64%) · B 14/26 (53%) |
| `r13` | **A 15/21 (71%)** · B 14/26 (53%) |

Produced by `probes/band_below.py <revision dir>`, which ships with this slice. **The three pre-r13 rows
used to be quoted as A 11/17 · B 14/25 from a throw-away script that is not in the repository, and one
column of that table could not be reproduced** — `band_below.py` says 14/26 at B, not 14/25. The window
is fixed by the probe now, so the differences between rows are real; the old absolute values are not
quoted anywhere any more. Both figures are two extra columns wide in r13 because the hand is wider.

The band below the hand is the load continuing past the hand: it is what a reader needs to see the hand
as *on* the edge rather than *on* the face. r13 raises A from 64% to 71% and leaves B where it was; the
change is a consequence of A's wider hand, not a cue aimed at this number.

**What r13 changed, and the measurement behind each.**

1. **The palm reaches its documented width.** `wide` has always been documented as half the hand's
   width along the slab — 6.55 cm, 13.1 cm, 34 px — but the outline only ever spanned `pf` −1.00..+0.45,
   i.e. 1.45 of the 2.0 half-widths, 24.7 px. Three lobes across 24.7 px are 8 px each, which is a rake;
   the file itself records twice that hands below ~30 px read as a ladder. `wrist_p` 0.45 → 0.95 of
   `wide` moves only the wrist station; the fingers do not move, because they are placed on the drawn
   edge. Measured effect on the shipped PNG: A's hook columns 4/15 → 9/20, band-below-hand 64% → 71%,
   hand columns 15 → 20; B's hook 1/22 → 12/24, hand columns 22 → 24. Skin over bare background stays
   0 at A (strict test: skin pixel whose 4-neighbour is exactly background).
2. **The window sill's value.** 1.55 → 1.16. At 1.55 it rendered #b6b8b6 (182,184,181) as a 146 × 7 px
   bar at paper x 104–250, y 283–290 — directly under A's fist (y 246–275), two units off the load's own
   side face #b4ae9e. Two independent cold readers of r11 named that exact rectangle as the first thing
   that broke the picture. Now #777B76, one step up from the wall and continuous with the spill beneath
   it; the bar is still drawn, so the ledge still reads.
3. **The rail's colour was wrong, and the owner named it.** `RAIL` #3c3a36 against `STAIR_RISER` #3f3d38
   is a three-unit step, and the rail passes in front of riser faces along its whole run — so it
   disappeared into them. Its lit edge `shade(RAIL, 1.50)` came out #9e9c9a, ten units from the tread's
   nosing #a8a296, so a rail's lit top and a step's nosing shared a value. Now #2f2c27: sixteen units
   below the riser (63,61,56) and sixteen to nineteen below the wall (93,98,92); its lit edge is #979593,
   seventeen units from the nosing instead of ten. Measured on the PNG: the rail's fill moves from
   (60,58,54) to (47,44,39) with 783 px in the sampled window, so it is drawn and it is no longer the
   riser's value.

**Two cues were tried and measured out — do not retry them.** Shortening the fingertips (`TIP_BANDS` 1.02 → 0.62)
was built and measured: B's band-below-hand fell from 56% to 48%. Moving the hand's contact shadow from
4.37–5.37 cm (i.e. entirely past the band's 4.23 cm outer silhouette, on bare background) back onto the
band was built and measured: B fell from 56% to 36%, because the shadow eats the band colour it needs to
sit on. Both percentages come from the throw-away counter that produced them, not from the shipped
probe: that counter reads a 56% baseline at B on r12 where `band_below.py` reads 53%, so the two are
not interchangeable to the point. The direction and the rough size of both drops were measured twice
and are not in doubt. Both variant builds are gone; what survives is the note in `haul/parts_grip.py`
and this paragraph. Neither shipped. Both are recorded in `haul/parts_grip.py` with their numbers so the next person
does not rediscover them; the honest state is that object contact at the grip is **not shown** and, at a
grip where the fingertips already reach the band's outer edge, cannot be shown by either cue.

## Two defects the build does not catch

Neither is asserted by any report field, and both were found by looking at pixels rather than at the
source. Both are **fixed in r9**; they are kept here because the fix is the interesting part.

1. **`shade()` overflowed and emitted an invalid colour. — FIXED in r6 (`figure.py::_chan`).**
   `shade(code, k)` with `k > 1` used to map `v + (255-v)*(k-1)` without clamping, so a bright request
   crossed 255 and the three channels concatenated into a nine-digit string: `shade("#3c3a36", 2.1)`
   returned `"#112112113"`. `rail-top` was drawn with it, librsvg dropped the invalid fill, and the
   handrail's lit edge rendered as pure black (bbox x 304–389, y 374–452 on r5). The clamp lives in
   `_chan()` now, so no caller can emit an out-of-range colour.

   Measured on the shipped files, all ten revisions (`REUSE.md` has the table): the invalid hex is
   present in r0–r5 and gone from r6 on; pure-black pixels are 163 / 139 / 139 / 120 / 86 / 86 for
   r0–r5 and **0 in r6–r9**. An earlier draft of this line said r7; the PNGs say r6.

2. **The handrail's lower end. — changed in r7, still softened by B's sleeve.** `parts_stair.wall()`
   used to run the rail to `(BOTTOM_X, STREET_Y + RAIL_RISE)` with no terminating post. r7 moved the
   newel from `BOTTOM_X − 1.5` to `BOTTOM_X + 1.5` (paper x ≈ 388–400) because the first position was
   hidden behind B's legs. It is now drawn and visible, but at 5× the rail's last stretch and the
   newel's top are both crossed by B's near sleeve, so the termination reads as "a grey post next to
   him" rather than "the rail's end". Unresolved, and honestly a composition problem (three vertical
   elements within 30 px) rather than a missing polygon.
