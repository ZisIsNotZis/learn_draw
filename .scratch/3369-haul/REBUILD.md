# REBUILD

The delivered frame is **`evidence/r15/`** — SVG `cd48f420…`, PNG `862932ea…`, 55,605 B,
640×700, 82 pieces, 2,052 faces, 118 visible depth-resolved paths, no strokes, no clip, no paint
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
| `r13` | `7eb79cb6…` | `07fe8dfc…` | 58,019 | 2,097 | 123 | **the palm reaches its documented width** (`wrist_p` 0.45 → 0.95 of `wide`: 24.7 → ~34 px along the slab); **window sill 1.55 → 1.16** (it rendered #b6b8b6, a ~22 px bar under A's fist, 2/10/24 per channel off the load's side face; named by m and n); **rail #3c3a36 → #2f2c27** (three units off the riser, so it vanished into it) |
| `r14` | `8757d342…` | `583db689…` | 55,732 | 2,051 | 119 | **the hand goes UNDER the load** — `hand_hook` → `hand_under`: fingertips rest on the side band 1.2 cm past the drawn edge; the palm's centre sits `PALM_BELOW` 3.1 cm past the band's 4.23 cm outer silhouette, so the hand's lowest point is 9.23 cm from the drawn edge — 8 px of skin against background with the object on it. A whole arm reaches; A's body moves behind the load, A's trunk lean −8.5° → −12.3°. Up to r13 the majority of each hand had load colour above *and* below it (A 264 of 417 skin px, B 288 of 544) — a hand in front of a surface, which is why thirteen rounds of tuning the hook never read. Measured across all sixteen revisions, A carries that signature in r0–r13 and B in r4–r13 (B reads 0 on-face in r0–r3); r14–r15 are the first revisions where neither hand has an on-face pixel. Judged by one blind reader (a); numbers in `probes/hand_support.py` |
| `r15` | `cd48f420…` | `862932ea…` | 55,605 | 2,052 | 118 | **two objects that offered a false support are removed, and neither is a hand.** (1) The newel's top drops 8 cm (`parts_stair.CAP_DROP`): on r14 the load's underside passed 1–3 px above the pale cap at x 404–434, so the picture offered the post as a second support beside the real one — the blind read of r14 said exactly that. Measured: the cap's lit tone moves from y 400–401 to y 420–422 (20 px lower) and the load's band bottom at x 404–412 (y 382–385) is unchanged, so the bar no longer sits under the load. (2) B's far-sleeve cap no longer reaches the load's top face: the `shade(COAT, 0.86)` tone #3d3128 that occupied x 378–396, y 308–313 on r14 (31 px) is **0 px** on r15. r14→r15 differ in **349 px**, in three clusters: x 398–409 / y 398–424 (222 px, the newel), x 376–396 / y 308–313 (70 px, the lump), 81 px of antialias elsewhere. `probes/hand_support.py` reads identically on both (A 0/115 +18 px, B 0/194 +26 px): the hands did not move, and r15 claims nothing about them |

Only **r15** is reproduced by this tree's source. Every earlier revision is kept because cold reads
quote its coordinates, and each one is still checked for internal self-consistency (its
`build-report.json` must agree with its own two files), so a stale report cannot hide behind a newer
build. That is a real limit of this slice: there is one buildable source, not fifteen.

**r10 and r11 were built in `study/look/` and were not frozen when their reads came back.** That was a
traceability defect: a cold read whose PNG is not in the repository cannot be re-derived, only believed.
Both are frozen here with their own reports, so `verify.py` now re-checks them like any other revision.
## Run it

From the repository root:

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
   PNG. A check that cannot fail is not a check. Since r14 the flag makes `ctypes.util.find_library`
   return None, so the SVG is composed and the PNG step fails on the missing `rsvg_handle_new_from_data`
   symbol — the real failure path. (Before r14 it raised before `from limb import raster`, so what it
   proved was "the build honours a flag"; an independent review caught that.)

   **Since r15, that failure is readable, and the exit code is unchanged.** A missing `librsvg-2` used to
   surface as forty lines of `ctypes` traceback; `verify.py` now prints the build's own diagnosis above
   the traceback — which library, whose problem, what to install, which command to re-run — and still
   exits 1 with no PNG. Measured output of run 3 on this machine:

   ```
   build-haul.py: CANNOT MAKE THE PNG -- the system library librsvg-2 (which needs cairo)
   is not available to this Python. The SVG was written; no PNG was made.
     what went wrong : librsvg's C function `rsvg_handle_new_from_data` is not in the loaded library
     whose problem   : this machine, not the drawing. Nothing is wrong with the source.
     to fix          : install librsvg2 and cairo, e.g.
     written so far  : …/no-rasteriser/artwork.svg
     then re-run     : .venv/bin/python .scratch/3369-haul/verify.py
     note            : HAUL_FORCE_NO_RASTERISER is set, so a missing-library failure here is EXPECTED
   [3] no rasteriser  exit 1 (must be non-zero)
   ```

   The message is classified from the exception, not assumed: only a library-loading error is described
   as a missing dependency, and anything else is reported as itself with no dependency advice. Two bugs
   found while building this, both now fixed and both reproduced as tests: an unwritable target
   (`artwork.png` existing as a directory) used to be misreported as "librsvg is missing", and the
   handler itself crashed with `IndexError` when the underlying exception had no message text. The
   unwritable case is now checked *before* drawing and says what is in the way.

It exits 0 only when all three hold, and also fails if any revision's `build-report.json` disagrees
with its own shipped files.

**This is the fixed entry.** The first version hard-coded `evidence/r0` and was never updated when the
source advanced, so it reported four `MISMATCH` lines and exit 1 on a tree that was in fact correct.
Anyone who ran it before that fix got a false failure — not a false pass. `verify.py` now picks the
highest `evidence/rN` and fails if that revision does not match.

## Evidence that it reproduces

Last run on this machine, 2026-11-28:
```
revisions r0, r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15; reproducing r15
shipped svg cd48f4209c23aed8cf041af73dd12db0eea3b2022197f2f56c582947d9865147
shipped png 862932eae66a699b2299b6dbe07fe153a0b2f7c66a823742cc057a83f0f8d1ea
[1] in place       exit 0
    artwork.svg  MATCH
    artwork.png  MATCH
[2] clean room     exit 0
    artwork.svg  MATCH
    artwork.png  MATCH
[3] no rasteriser  exit 1 (must be non-zero)
REPRODUCTION VERIFIED  r15  svg cd48f4209c23…  png 862932eae66a…
```

- PNG `862932ea…`, 55,605 B, rendered by `limb.raster` = librsvg-2 → cairo. **No browser involved.**
- The same SVG through a different rasteriser (Skia, a browser) will not be byte-identical. That is a
  project-wide fact about PNG rasterisation, not a defect of this picture.
- Earlier revisions are not rewritten by later ones: `evidence/r0/` still hashes `442a60e6…` /
  `c7738894…`.

## The vendored pair

| file | sha256 | identical copy at |
|---|---|---|
| `vendor/vector_visibility.py` | `fa4c31ac…` | `<repo>/scripts/vector_visibility.py` |
| `vendor/limb.py` | `6cc0aebe…` | `<repo>/.scratch/3279-original/limb.py` |
Every grip is a computed number, not prose. In `evidence/r15/` (unchanged from r14 — r15 moves no hand):

| field | value | why it is there |
|---|---|---|
| `load_thickness_cm` | 24.17 | below ~20 cm the slab's proportion is a plank's (see `NOTES.md`) |
| `load_length_cm` / thickness | 6.09 | r0 measured 8.42 — that is why no cold reader could name it |
| `hand_span_cm` | 114.72 | the two near hands, the only things in front of the load (122.31 in r13: A's hand moved 7.6 cm inboard). `hand_span_minus_load_cm` = 32.51 |
| `a_hand_off_top_end_cm` | 16.73 | A's hand sits 16.7 cm in from the top end, on the drawn edge (9.23 in r13) |
| `b_hand_inboard_of_end_cm` | 15.69 | B's near hand is 15.7 cm inboard — moved out from 26.0 in r3 |
| `sag_below_grip_chord_px` | 38.5 | the spine's droop at mid-span, measured against its own chord (42.3 in r13) |
| `a_trunk_lean_deg` / `b_trunk_lean_deg` | -12.3 / -7.5 | hip→neck from vertical; negative = hips forward under the load. A was -0.5 through r11 and -8.5 in r12–r13; the under-carry pose levers the trunk further |
| `load_outer_silhouette_cm` | 4.23 | the load's visible boundary from the face's drawn edge to the outer edge of its side band. **The object ends there, not at the face edge** |
| `a_hand_tip_on_band_cm` / `b_…` | 1.2 | fingertips rest 1.2 cm past the drawn edge — inside the band, so there is contact |
| `a_hand_palm_below_band_cm` / `b_…` | 9.23 | the hand's lowest extent is 9.23 cm from the drawn edge, i.e. 5.0 cm past the 4.23 cm silhouette — the hand is UNDER the object, against background. `build-haul.py` refuses to write a report unless `0 < tip < 4.23` and `palm > 5.23` at **both** grips |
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
| `r14` | A 0/12 (0%) · B 1/12 (8%) — the band is no longer *below* the hand because the hand is below the band |
| `r15` | identical to r14 — r15 moves no hand |

**`band_below.py` and `edge_seen.py` stop being criteria at r14, and this is the reason stated as a
number rather than an excuse.** Both ask whether the load continues past a hand hooked OVER its edge.
r14 replaces that hand with one that holds the load from underneath, so `edge_seen` reads 0 hook / 100%
edge-visible at both grips and `band_below` collapses to 0/12 and 1/12. The picture did not regress; the
criterion stopped describing the construction. The r14 criterion is `probes/hand_support.py`:

| rev | per hand: on_face / supported skin px, deepest skin below the load's silhouette |
|---|---|
| `r13` A | 264 / 153, **+35 px** — the hook: skin on the face *and* hanging past it |
| `r13` B | 288 / 256, +28 px |
| `r14` A | **0 / 115, +18 px** — no skin with load below it: nothing lies on the face |
| `r14` B | **0 / 194, +26 px** |
| `r15` A | **0 / 115, +18 px** — re-run on the shipped r15; the same numbers, because r15 moves no hand |
| `r15` B | **0 / 194, +26 px** |

That zero is the point: through r13 the *majority* of each hand had load above and below it, which is
what a hand in front of a surface looks like. Both r14 hands — and both r15 hands, unchanged — have no
such pixel at all and much of their skin past the object's own boundary. Whether a reader sees weight in that is the blind-read question,
not this table's.

Produced by `probes/band_below.py <revision dir>`, which ships with this slice. **The three pre-r13 rows
used to be quoted as A 11/17 · B 14/25 from a throw-away script that is not in the repository, and one
column of that table could not be reproduced** — `band_below.py` says 14/26 at B, not 14/25. The window
is fixed by the probe now, so the differences between rows are real. The pre-r13 figure 14/25 still
appears where it is *explained* as wrong (`probes/band_below.py:15`, `haul/parts_grip.py`), and that is
intended: it is quoted to be corrected, not as a measurement.

The band below the hand is the load continuing past the hand: it is what a reader needs to see the hand
as *on* the edge rather than *on* the face. r13 raises A from 64% to 71% and leaves B where it was; that
change is a consequence of A's wider hand, not a cue aimed at this number. r14 removes the premise:
with the hand under the object there is no band left below it, so the measure goes to 0% at A and 8% at
B — see the `hand_support.py` table above.

**What r13 changed, and the measurement behind each.**

1. **The palm reaches its documented width.** `wide` has always been documented as half the hand's
   width along the slab — 6.55 cm, 13.1 cm, 34 px — but the outline only ever spanned `pf` −1.00..+0.45,
   i.e. 1.45 of the 2.0 half-widths, 24.7 px. Three lobes across 24.7 px are 8 px each, which is a rake;
   the file itself records twice that hands below ~30 px read as a ladder. `wrist_p` 0.45 → 0.95 of
   `wide` moves only the wrist station; the fingers do not move, because they are placed on the drawn
   edge. Measured effect on the shipped PNG: A's hook columns 4/15 → 9/20, band-below-hand 64% → 71%,
   hand columns 15 → 20; B's hook 1/22 → 12/24, hand columns 22 → 24. Skin over bare background stays
   0 at A (strict test: skin pixel whose 4-neighbour is exactly background). Stated plainly, because it
   is easy to read more into this: **the change is large at A and nearly nil at B.** A's hand grew ~25%
   (15 → 20 columns); B gained **one** visible column (22 → 24 measured over a wider window, and its
   band-below-hand count is unchanged at 26/26 = 53%). Hand width was A's problem and not B's, so no
   single number in this table explains why both hands failed to read.
2. **The window sill's value.** 1.55 → 1.16. At 1.55 it rendered #b6b8b6 (182,184,182) as a bar
   21–23 px long and 5 px deep, visible at x 104–124, y 284–288 in r11 and x 109–124 in r12 (95 and 68
   px of that tone), directly under A's fist (y 246–275) and 2/10/24 per channel off the load's own
   side face #b4ae9e. Its authored path is a little wider — 22.7 px at r11, 18.5 px at r12 as emitted —
   and the "146 px" printed here in earlier drafts mixed the path's authored width with its visible
   run; the pixels say 23 px. **Named by m (r7: "Pale grey bar x104-126, y284-288 (#b6b8b6), 4 px
   thick, floating under the left hand; the brightest element in that corner, attached to nothing
   drawn") and n (r8: "a light-grey horizontal bar, 18 px long, 3 px thick, (143,149,145) at x104–122 /
   y283–285 … connects to nothing"), not by the r11 readers.** z (r12) named it too, but only as "I
   cannot explain" — twice, and its second quote is the bar. y's x93–107 patch is a different thing
   (the load's own end face, per the depth probe below), so it is not evidence for the sill. Among
   tones with more than 50 px, #b6b8b6 is the 4th brightest by summed RGB in r12 (623, 620, 591, 548),
   third among the flat fills — the 620 tone is a 52 px antialias step between the load's two faces.
   Now #777B76, one step up from the wall and continuous with the spill beneath it; the bar is still
   drawn, and the count is per revision rather than a range: **68 px at x 109–124 / y 284–288 in r13**,
   **47 px at x 119–130 / y 284–288 in r14 and r15** (re-measured on the shipped PNG). The visible run
   moves right and shortens by 4 px, which is consistent with A's hand sitting further inboard since
   r14 — but that link is inference, not measurement: what is measured is that the bar is still drawn
   and still ~12–16 px long, so the ledge still reads.
3. **The rail's colour was wrong, and the owner named it.** `RAIL` #3c3a36 against `STAIR_RISER` #3f3d38
   is a three-unit step, and the rail passes in front of riser faces along its whole run — so it
   disappeared into them. Its lit edge `shade(RAIL, 1.50)` came out #9e9c9a, ten units from the tread's
   nosing #a8a296, so a rail's lit top and a step's nosing shared a value. Now #2f2c27: sixteen units
   below the riser (63,61,56) — measured on the PNG as (−16,−17,−17) per channel — and 46 to 54 below
   the wall (93,98,92), not the "sixteen to nineteen" earlier drafts printed (that was the riser gap).
   Its lit edge moves #9e9c9a → #979593 (151,150,147), seventeen units from the nosing (168,162,150)
   instead of ten. Measured on the PNG: the rail's fill moves from (60,58,54) to (47,44,39), and that
   fill is 5,630 px of the frame, so it is drawn and it is no longer the riser's value.

**What r14 changed, and the measurement behind each.**

1. **The hand goes under the load.** `hand_hook` → `hand_under`. Fingertips rest 1.2 cm past the drawn
   edge, on the band; the palm hangs past the band's outer silhouette, against background. The reason is
   a measurement on r13, not a preference: `probes/hand_support.py` finds that **most of each hand has
   load colour above it and below it** (A 264 of 417 skin px on the face, B 288 of 544) — a hand in
   front of a surface, which is exactly what every cold reader from r9 to r13 described. r14's numbers are
   0 on-face / 115 supported at A and 0 / 194 at B. The hand is 13.1 cm wide along the slab (34 px), the
   width r13 established, and the outline stays CONVEX: a concave multi-lobe outline plus `smooth()`
   folds and renders as a crescent, which was built and seen on the way here.
2. **A whole arm reaches it.** A's sleeve now ends at 0.90 of the elbow→wrist chord instead of stopping
   short of the hand; B's at 0.88. The forearm is what connects a hand under a load to a body.
3. **A's body moves behind the load** (depth 29–30 → 17.2–18.6) so the arm can pass in front of the
   slab without the coat cutting it; A's hand sits at depth 33.6, the near side. A's trunk lean goes
   −8.5° → **−12.3°**, hip down 73 mm, shoulders 7–8 cm lower, front knee 32 mm further forward — the
   body under a load it is now holding from below.
4. **A's grip station moves inboard**, `GRIP_U` 0.130 → 0.165: the hand span drops to 114.72 cm and A's
   hand sits 16.73 cm from the top end instead of 9.23, because a hand under the end would have nothing
   beneath it.

**What the two new report fields are, and are not.** `*_hand_tip_on_band_cm` and
`*_hand_palm_below_band_cm` are the construction's **targets**, computed from the same three constants
for both grips (`hand_span()` ignores its `tag`) — they are not measurements of the rendered hand. What
`build-haul.py` asserts with them is that the construction still puts the tips inside the band and the
palm past it; what actually decides the picture is `probes/hand_support.py` on the PNG, and the blind
read after that. Stated here because the previous round's criterion was arithmetic dressed as a
measurement (`edge_seen`-by-report), and that is the failure this slice keeps repeating.

**What r15 changed, and the measurement behind each.**

r15 is not a hand revision. `probes/hand_support.py` reads **identically** on r14 and r15 (A 0/115
+18 px, B 0/194 +26 px), so nothing here is claimed about the grip. Both changes remove something the
picture was offering as a *second, false support* next to the real one.

1. **The newel's top comes down 8 cm** (`parts_stair.CAP_DROP = 8.0`). A blind read of r14 measured the
   load's underside passing 1–3 px **above** the pale cap at x 404–434 and drew the conclusion the
   pixels invite: "the bench appears to rest on the post rather than the person". Nothing was meant to
   touch there — the newel exists to end the handrail (`R17`), not to hold the load — but at that height
   it competed with B's hand. Measured on the shipped PNG: the cap's lit tone (161,160,158) moves from
   x 400–407 / y 400–401 to x 402–407 / y 420–422, **20 px lower**; the load's side band bottoms out at
   y 382–385 in columns x 404–412 in *both* revisions, so the bar no longer sits under the slab. The
   post still lands under the rail's own end, which is its only job.
2. **B's far sleeve no longer reaches the load's top face.** The `shade(COAT, 0.86)` tone #3d3128 =
   (61,49,40) occupied x 378–396, y 308–313 on r14 — 31 px of a sleeve cap printed on the load's upper
   face, which the r14 read called "a dark lump … could be a knot or shadow, not a hand". On r15 that
   tone is **0 px**, because the cap now ends at `toward(el, hand, 0.80)`.

**The whole r14→r15 delta, measured:** 349 differing pixels, all in three clusters — x 398–409 / y 398–424
(222 px, the newel), x 376–396 / y 308–313 (70 px, the sleeve cap), and 81 px of antialias along the
rail and the load's lower edge. Nothing at either hand, nothing in A's figure (x < 380, apart from 4 px
of antialias at x 52–55 / y 291–318), nothing on the stair treads. The tone census moves only where it
should: #3d3128 31 → 0 px; RAIL fill (47,44,39) 5,630 → 5,551 px; background (74,78,74) +138 px.

**What the blind read of r15 said** (reader `b`, `evidence/r15/READ.md`, on these exact bytes).
It reached the same shape of answer as the r14 read, which is what a second read is for: the weight is on
the shoulders (left, load underside and navy coat top 0–3 px apart with true zero-gap columns at x 78 and
x 102; right, 0–3 px over x 326–362), both hands brace rather than carry, and the verdict is **HEAVY**.
It confirmed the sleeve lump is gone and that the newel no longer offers a cap under the load.

It also found **the newel fix incomplete, and that is a real defect**: the load's underside passes 2–3 px
above the *other two* rail posts — x 191–199 (top y 347–351) and x 258–266 (top y 377–380) — with gap
tones (61,59,54) and (53,51,48) within ~14 levels of the post fill, so, in the reader's words, "the gap
does not read as a gap. This is what could turn 'carried' into 'resting'". Measured here: **0 background
rows** separate load from post at every one of those columns — the posts are held off by outline and
shadow tones, not by visible air. Those two posts are unchanged since r13; r15 lowered only the newel,
because that is the one the r14 read named. **So r15 removes one false support and leaves two.**

**What r15 does not fix.** The overhang. The r14 read measured the free run from x 434 (~28 px); the r15
read measures it from x 404 (~58 px) and identifies what lies under it as a flat (74,78,74) patch with no
bright edge of its own — shadow on floor, not a support. The two readings disagree about the start column,
which is the honest reason to quote the range and neither number: a free end with nothing but shadow
beneath it. The counter-lean question is also open. One read per revision is still one read each.

**Two cues were tried and measured out — do not retry them.** Shortening the fingertips (`TIP_BANDS` 1.02 → 0.62)
was built and measured: B's band-below-hand fell from 56% to 48%. Moving the hand's contact shadow from
4.37–5.37 cm (i.e. entirely past the band's 4.23 cm outer silhouette, on bare background) back onto the
band was built and measured: B fell from 56% to 36%, because the shadow eats the band colour it needs to
sit on. Both percentages come from the throw-away counter that produced them, not from the shipped
probe: that counter reads a 56% baseline at B on r12 where `band_below.py` reads 53%, so the two are
not interchangeable to the point. Both were attempts to make a hand that lay ON the load read as
holding it; r14 stops trying, and both cues are moot at a hand under the object. The direction and the
rough size of both drops were measured twice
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
