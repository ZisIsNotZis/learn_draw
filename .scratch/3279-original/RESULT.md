# #3279 — original picture + transfer comparison

**Status: delivered and read on both plates. Plate 1 passes all three terms on an outsider's read of the
current frame. Plate 2's object failed an earlier read, was rebuilt twice on the failure, and the shipped
frame now passes on an outsider's read at 1:1 with no zoom. The two claims stay separate: the read is a
reading receipt, the rebuild is a byte receipt, and neither substitutes for the other.**

## What this is

Two drawings, made by code, from a frozen one-page line (`PROTOCOL.md`, written before any image):

| plate | subject | what it is for |
| --- | --- | --- |
| `out/plate1.png` | "Unloading" — a standing worker on a pier lowers a crate to a second worker at a hand-cart on the lower quay | the picture: posture, three separate distances, and a story a stranger can name |
| `out/plate2.png` | "The ledge" — one seated figure writing in an open ledger on a desk-height side ledge | the transfer test: same builder, same camera, different subject |

Both are drawn in SVG from computed depth (`vector_visibility.visible_regions`) and rasterised with
librsvg. Nothing is traced, sampled or generated from pixels.

## Acceptance and rebuild are two different commands

A reader who wants to know *"is what is in this repository the thing that was delivered, complete?"* runs
one read-only command. A reader who wants the drawing regenerated runs another. Keeping them apart is the
whole point: an entry that rebuilds before it checks can heal a missing file and then congratulate itself.

```sh
# ACCEPTANCE — read-only. Inspects out/ exactly as committed, writes nothing, anywhere.
python verify.py

# REBUILD — writes the plates into ./out (or --outdir DIR), then stops.
./build.sh
./build.sh --outdir DIR

# REBUILD + ACCEPTANCE in one go, for convenience only.
./build.sh --verify
```

`python verify.py` is the gate. It makes four claims and exits non-zero on any of them:

1. **The delivery is complete.** All four shipped artifacts — `plate1.png`, `plate1.svg`, `plate2.png`,
   `plate2.svg` — exist and are non-empty. A hole is named (`MISSING out/plate2.png`) and is a failure,
   never a skip.
2. **The rebuild is stable.** Each plate is built twice into a temporary directory; the PNG *and* the
   SVG bytes must match each other.
3. **The rebuild IS the shipped drawing**, per format. Each rebuilt artifact is re-hashed against the
   committed one and reported `holds` or `DIFFERS`. A stable rebuild of the wrong picture is a failed
delivery, so `DIFFERS` fails. SVG is checked as well as PNG, because the SVG is the drawing and the
   PNG is its rendering: shipping one without the other would hand a reader two pictures under one name.
4. **No authored paint order** in `limb.py`, `plate1.py`, `plate2.py`.

`build.sh --verify` runs the same gate (it calls `verify.py`, so there is one implementation, not two that
drift) *before* doing any build, and it does not build afterwards either: a verification run leaves the
artifacts exactly as it found them.

### Proven failure paths, in the state that produced them

| what was done | result |
| --- | --- |
| `out/plate2.png` deleted, then `python verify.py` | `MISSING out/plate2.png` → `RESULT: FAIL` → **exit 1**, and the file stays deleted |
| a different PNG dropped into `out/` | `shipped out/plate1.png DIFFERS` → `RESULT: FAIL` → **exit 1** |
| complete set, `python verify.py` | `RESULT: PASS`, exit 0, tree **byte-identical** afterwards (`find | xargs sha256sum` before/after: no diff; no `checkA/`, no `__pycache__` left behind) |
| bare copy outside the repo, only `vector_visibility.py` beside it | `PYTHON=… ./build.sh --verify` → `RESULT: PASS`, exit 0 |

The last row is why an acceptance run can be trusted from a plain copy — and it is also why the two
commands must stay separate: on a copy where `out/` is missing a plate, `./build.sh` would *fix* it,
while `python verify.py` reports it.

## Shipped receipts (earned, not claimed)

| evidence | value |
| --- | --- |
| `out/plate1.png` | 39 006 B, sha `0c4dc4237465f90a728d8a145a587a8c9267a2f576c36c00e7d8385603d307c6` |
| `out/plate1.svg` | 287 505 B, sha `81df0ccf6ba479bf48de600ae5bb9171133e91a6652639a785c693bff1442630` |
| `out/plate2.png` | 29 872 B, sha `2053ae79bb9d97260a368c46513fb8bb29c468a746ddc38724436a77b07600f2` |
| `out/plate2.svg` | 184 103 B, sha `a9435411b6390b20a94a9d6bedaed68fa2e3e06f5a45b700aa0b42f22a12471f` |
| two runs, separate outdirs, both plates | byte-identical (`verify.py` → `PASS`) |
| depth scan, `limb.py` / `plate1.py` / `plate2.py` | no `z:`, no layer, no clip, no stroke — no authored paint order |
| ordinary entry, no `--ref` | `sh scripts/draw check out/plate1.png` **exit 0**, wrote `draft-fullres.png` |
| solver, plate 2 | `span=39.777 bones=46.0+44.0 (slack 50.223)`, `elbow=[25.0,167.43,63.28]` — computed from this figure's own shoulder to the page, never copied from plate 1 |
| hand on the page, plate 2 | `pad u 44.0..48.0 on near leaf 33..58 -> inside`, `sole=138.2 page=137.7` — printed by the build, measured against the leaf, not the ledge |
| pen on the page, plate 2 | `nib=[48.2,136.84,33.6] on page at 136.5 -> u 47.4..49.0 v 33.6 -> on the near leaf` — the nib is computed from `ledger_top`, so contact is a measurement, not an eyeball |
| ordinary entry, both plates | `sh scripts/draw check out/plate{1,2}.png` → **exit 0** each, writing `draft-fullres.png` at 1:1 |
| bare copy, outside the repo | `PYTHON=/…/.venv/bin/python ./build.sh --verify` in `/tmp` with only `vector_visibility.py` beside it → `VERIFY: PASS`, exit 0 |
| no glyphs in the drawing | `grep -c '<text' out/*.svg` → **0** for both plates; no `font-family` anywhere |
| acceptance is read-only | `python verify.py` → `RESULT: PASS`, exit 0, and `find . -type f \| xargs sha256sum` before/after is **identical**: no `checkA/`, no `__pycache__` |
| independence of the check | the supervisor rebuilt this directory in `/var/tmp` and reported both PNGs *and* both SVGs byte-matching; this round also reproduced it locally in `/tmp` |
| failure path, tampered copy | `shipped out/plate1.png DIFFERS` → `RESULT: FAIL` → **exit 1** (a different PNG dropped into `out/`) |
| shipped plate-1 arrangement, scored | `fails: []`, bed_x `286..365`, body_x `377..418`, gap **12.2 px**, hand→bed **72 px**, box→hand **13.8 px**, receiver spans `63.44/68.55` of 90 |
| transfer basis | `plate1.py:12` and `plate2.py:14` both `import limb`; neither owns projection, culling or the solver |

## The independent readings that drove this work

`.scratch/3279-original/READING.md`, verbatim and unprompted, three reads in sequence: against the first
frames, plate 1's pose and story read but "the cart looks parked beside — I can't read the crate landing on
it", and plate 2 was "sitting and leaning forward" with a target that was not a ledger. After the cart
moved in depth and the book got a real valley, plate 1 passed and plate 2's object still failed ("can't
tell it is an *open* ledger", "the hand looks like it lands beside the book"). After the page ramp and the
pen, plate 2 passed. Every failure was cleared by changing the drawing, which is what the failure policy
licenses, and each of the three reads is recorded in the same file with the frame's digest it was made
against — so a receipt can be checked to have been made against the bytes it claims.

## What changed, and why each change was the root cause

1. **Term 2 was a geometry defect, not a tuning miss.** At `TURN=42°` a unit of `v` adds only
   `sin(42°)=0.67 px` of screen x, so the cart and the receiver *cannot* be separated sideways; four
   earlier placements each relocated the failure. The cart must instead be separated from the body **in
   depth**, with the receiver nearer the viewer than the whole deck. `probe_layout.py` searched the
   space instead of guessing: **111 feasible placements**, and the shipped one is the top row after also
   requiring a bent elbow on *both* figures.
2. **A measurement bug had hidden the fix.** The probe first projected the receiver's hands at the crate's
   depth, which made every placement fail `box->hand` by 1.2 px (the hands looked like they were inside
   the box). A hand's screen height depends on the hand's own depth, so it must be projected there.
3. **The crate sits lower (`h 215 → 174`)** so the sender holds it with a bend (`57.06/79.60`) and the
   receiver reaches it with a bend (`63.44/68.55`), rather than at full stretch.
4. **The cart's bed now covers the crate's screen column.** Bed centre `(-10,10)` gives bed x `286..365`
   against crate x `297..371`: the load has an address below it, and both wheels stand outside the
   receiver's body column, so iron never crosses the hand→bed gap.
5. **The ledger had no valley, only a comment claiming one.** The first "open book" was six
   axis-aligned `box`es, so its top was flat; the supervisor's second read correctly said so again. The
   rebuild adds `Mesh.wedge` (a slab whose top slopes across u) and builds a *real* V: leaves rising
   `14` units from a gutter to open edges. The valley must splay across **u**, because `y` gains only
   `TILT=0.30` per unit of depth against `sin(TURN)=0.67` of screen x per unit of u, so a V built in
   depth is largely cancelled by the camera; across u it maps straight onto screen y.
6. **The hand was beside the book, and its position was the tell.** The old palm sat at `v=42` when the
   book ended at `v=40` — outside it — and on the *far* leaf, so the only visible page sat left of the
   hand. Now the palm rests on the **near** leaf at the leaf's own surface height (`ledger_top`), with
   the fingers pointing at the gutter and the far leaf in full view; the build asserts the pad is inside
   the page rather than trusting a constant.
7. **A unit bug made the first V render as a wall.** My new `wedge` added the slab's base to heights the
   plate already passed as absolute, giving a 127-high book a 240-high face (`try8`). Caught by measuring
   the faces' screen extent (`x 357..412, y 135..274`) instead of trusting the picture.
8. **The ledge was at hip height, not desk height.** At `LEDGE_TOP=112` the surface was 16 above the
   seat, so the forearm hung almost vertically and the hand passed *by* the book. It is now
   `SEAT_TOP+30`, a relation of the seat.
9. **A regression was reverted on evidence.** I had set plate 2's seat back to clear its occlusion of the
   thigh; with the seat behind the body the figure read as standing on two stilts. The outsider had
   already called the *recorded* seat "sitting" — so my judgment was the wrong one, and the seat is back.

## Both plates are now passed on outsiders' reads

- **Plate 1** — *"车移到箱子下方后，能读懂箱子是往车上卸"*: term 2 and term 3 in the reader's own words.
- **Plate 2** — *"不靠放大现在就能读出坐着，用笔在摊开的有字纸页上写"*: seated, writing with a pen, on an
  open page that has writing on it. Before that read the same reader had said *"更像两片灰板，停下来仔细看
  才猜到是书"*, and the two changes were made on that evidence, not on my taste.
- The protocol's rule held throughout: no term was moved, no second image was added to average over, and no
  reader's judgment is claimed as mine.

## The two fixes that turned "two grey slabs" into "an open page with writing"

Neither was a size tweak; each removed a concrete reason the object could not be named.

10. **A page must be pale in shade, not only in light.** The leaves were drawn in `LEDGER`, the *cover's* ramp,
   whose shaded value is close to the dusk air — so the brightest thing on the desk was the same value as the
   space behind it, and "two grey slabs" was an accurate description. `PAPER` is now its own ramp in
   `limb.py`, pale in the shaded zone as well as in the beam, and the cover/boards keep `LEDGER` so the pale
   leaves visibly sit *in* a bound volume.
11. **A writing figure needs the two objects that name the act.** Rules alone made a card: an open page with
    faint lines is paper, not accounts. The open leaf now carries four written entries and the near leaf the
    four rules under the hand. Line work is *geometry*, never authored paint order: each mark is a real face
    `0.8` above the leaf with the leaf's own slope, so `visible_regions` decides it like every other face, and
    the delivery's no-paint-order scan still finds nothing. A pen was added for the same reason: dark barrel
    rising clear of the hand with a pale band so it silhouettes against both sky and page, nib at
    `ledger_top(u)+0.35` — a pen is the only silhouette at desk scale that says *writing* rather than
    *reading*.

Both were caught by looking at the frame at 1:1 and at a 3x crop, in that order: the whole frame showed the
page finally reading as paper while the entries still read as hatching, and the crop showed the pen had been
placed too small and too dark to be seen at all. The point is recorded because it is the useful part: a
"placed" object is not a drawn object until it survives the resolution it ships at.

One falsification of the claim, since it would be easy to overstate: the "writing" is **geometry, not
letters**. There is no `<text>` element and no font in either SVG (`grep -c '<text' out/*.svg` → `0`), so a
reader who names an "open page with writing" is naming the *marks as a species*, not reading a sentence.
That is the honest limit of this plate: it says *a person is entering an account*, and it cannot say what
the account is. Stronger would be a page whose ink resolves under a beak — small, uneven marks rather than
four bars — which needs finer geometry than a 1:1 render of a 25-unit leaf can carry.

## Files

`PROTOCOL.md` (the frozen line, written first) · `READING.md` (the independent receipt, verbatim) ·
`limb.py` (shared builder) · `plate1.py`, `plate2.py` (vocabulary + relations only) ·
`probe_layout.py` (placement search) · `score_final.py` (scores the shipped arrangement) ·
`verify.py` (receipts) · `out/` (shipped) · `try*/`, `check*/` (intermediate and superseded, kept)
