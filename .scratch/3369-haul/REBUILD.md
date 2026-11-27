# REBUILD

The delivered frame is **`evidence/r9/`** — SVG `83132d34…`, PNG `006b8845…`, 55,596 B,
640×700, 82 pieces, 2,051 faces, 119 visible depth-resolved paths, no strokes, no clip, no paint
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

Only **r9** is reproduced by this tree's source. Every earlier revision is kept because cold reads
quote its coordinates, and each one is still checked for internal self-consistency (its
`build-report.json` must agree with its own two files), so a stale report cannot hide behind a newer
build. That is a real limit of this slice: there is one buildable source, not ten.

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
revisions r0, r1, r2, r3, r4, r5, r6, r7, r8, r9; reproducing r9
shipped svg 83132d347f97314e62ab17a3f05210af6ae2ac94ca82c736266258e516f7b9e6
shipped png 006b8845b6589c3a7c1072fe8e7db0d1d221c720263ad1751a0810d9e6678aad
[1] in place       exit 0
    artwork.svg  MATCH
    artwork.png  MATCH
[2] clean room     exit 0
    artwork.svg  MATCH
    artwork.png  MATCH
[3] no rasteriser  exit 1 (must be non-zero)
REPRODUCTION VERIFIED  r9  svg 83132d347f97…  png 006b8845b658…
```

- PNG `006b8845…`, 55,596 B, rendered by `limb.raster` = librsvg-2 → cairo. **No browser involved.**
- The same SVG through a different rasteriser (Skia, a browser) will not be byte-identical. That is a
  project-wide fact about PNG rasterisation, not a defect of this picture.
- Earlier revisions are not rewritten by later ones: `evidence/r0/` still hashes `442a60e6…` /
  `c7738894…`.

## The vendored pair

| file | sha256 | identical copy at |
|---|---|---|
| `vendor/vector_visibility.py` | `fa4c31ac…` | `<repo>/scripts/vector_visibility.py` |
| `vendor/limb.py` | `6cc0aebe…` | `<repo>/.scratch/3279-original/limb.py` |

Byte-identical copies; neither was edited for this picture. See `vendor/PROVENANCE.md`. They are
copied rather than imported so the clean-room run works with the project's `scripts/` nowhere on the
path — which is what the clean-room run proves.

## What `build-report.json` guarantees

Every grip is a computed number, not prose. In `evidence/r9/`:

| field | value | why it is there |
|---|---|---|
| `load_thickness_cm` | 24.17 | below ~20 cm the slab's proportion is a plank's (see `NOTES.md`) |
| `load_length_cm` / thickness | 6.09 | r0 measured 8.42 — that is why no cold reader could name it |
| `hand_span_cm` | 123.90 | the two near hands, the only things in front of the load |
| `a_hand_off_top_end_cm` | 9.23 | A's hand sits 9.2 cm in from the top end, on the drawn edge |
| `b_hand_inboard_of_end_cm` | 15.69 | B's near hand is 15.7 cm inboard — moved out from 26.0 in r3 |
| `sag_below_grip_chord_px` | 42.3 | the spine's droop at mid-span, measured against its own chord |
| `b_trunk_lean_deg` / `a_trunk_lean_deg` | -7.7 / -0.5 | hip→neck from vertical; negative = hips forward under the load |
| `riser_cm` / `tread_cm` | 18 / 26 | the flight; both boots of B on the lowest tread |
| `head_px` | 46.8 | the head's drawn height; below ~35 px a face stops reading |

If a hand drifts off the slab, the gap appears here as a distance before it is visible in the PNG.
It does **not** guarantee that a hand *reads* as gripping — see `NOTES.md`, which is the honest limit.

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
