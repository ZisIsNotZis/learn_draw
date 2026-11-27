# .scratch/3369-haul — two people carrying a long pale thing down an outside stair

One 640×700 cel picture, built the same way as the doorway frame: cel pieces with one depth each,
`vector_visibility` resolving occlusion, one SVG, one PNG through librsvg. No strokes, no clip paths,
no paint order.

**Entry — from the repository root, one command, no arguments, no browser:**

```bash
.venv/bin/python .scratch/3369-haul/verify.py
```

It rebuilds the shipped frame twice (in place, and from a copy of only `build-haul.py`, `haul/` and
`vendor/` in an empty directory), checks every earlier revision's `build-report.json` against its own
two files, and runs a negative control in which the rasteriser is removed and the build **must** fail.
`REPRODUCTION VERIFIED` / exit 0 only when all of that holds.

![the frame](evidence/r9/artwork.png)

## The shipped frame

`evidence/r9/` — SVG `83132d34…`, PNG `006b8845…`, 55,596 B, 640×700, 82 pieces, 2,051 faces, 119
visible depth-resolved paths. Rendered by `vendor/limb.raster` (librsvg-2 → cairo); a browser was
never involved and none is claimed.

**What it shows:** two figures, one on a landing and one two steps down, sharing one long pale load.
**What it does not show, and this is the slice's finding:** a hand that encloses the edge. Measured on
the shipped PNG, the load's pale face is visible on **both sides** of the skin in 14 rows at A and 6 at
B — each hand is painted on the load's flat face with the load continuing past it, so there is no edge
under its digits. Eight blind readers in four rounds said the grip was not there;
`READERS-ON-THE-FRAME.md` quotes them and names the one measurement that decides it.

A's hand at 8×. At y=262 the load's side band occupies x 95–98, A's skin runs x 101–119, and the load's
face resumes at x 122 and continues to the far end — pale on both sides of the hand, which is only
possible if the hand is drawn on the face rather than across the silhouette:

![A's hand, 8×](hand-notes/handA-8x.png)

Both crops are regenerable from the shipped PNG with `probes/hand_crops.py`. The 49 MB `look/`
working directory is not shipped; the reason for every change it produced is in `NOTES.md`.

## The revisions

Ten frames, each answering a named finding from a blind read. Only the last one is what the source
builds; the rest are kept because reports quote their coordinates and `verify.py` checks each one
against its own report.

| dir | what it was |
|---|---|
| `r0`–`r3` | first build → far hands deleted, collars reseated, sleeve leak fixed, real knee joints and a pinched/bulged load |
| `r4` | visible side band on the load's lower edge (thickness) |
| `r5` | the landing's mass — the one structural hole a reader could measure |
| `r6` | grip rewritten as one shared hook; each arm solved to the solved wrist |
| `r7` | hand datums derived from the load's *drawn* edge (`world.contour`); droop windowed between the grips |
| `r8` | `TIP_BANDS` 1.55 → 1.02 — no fingertip over bare background |
| `r9` | `SAG` 12 → 15 cm; B's hip 8 cm toward the load so the trunk counter-leans (−7.7°) |

`NOTES.md` has the reason for each, `REBUILD.md` the hashes and the run recipe.

## Files

| path | what it is |
|---|---|
| `verify.py` | the entry point: rebuilds and compares, plus a negative control that must fail |
| `build-haul.py` | pieces → `vendor/vector_visibility` → SVG → PNG via librsvg; writes a numeric `build-report.json` |
| `haul/world.py` | paper, joints, depths, the load's spine and its drawn contour, all in centimetres |
| `haul/cel.py`, `haul/figure.py`, `haul/tube.py` | cel builder, shading/clamping, the filleted limb |
| `haul/parts_*.py` | stair and rail, load, A, B, the shared grip |
| `vendor/` | `vector_visibility.py`, `limb.py` copied unmodified; hashes in `vendor/PROVENANCE.md` |
| `evidence/r0…r9/` | every revision's SVG, PNG and build report |
| `readers/{j,k,l,m,n,p,q}/READ.md` | the blind reads, verbatim, one PNG each |
| `probes/` | the scripts that produced the numbers quoted in the docs |
| `READERS-ON-THE-FRAME.md` | reader claim → what it caused, and the two findings that survived four rounds |
| `REBUILD.md` | the entry, the hashes, what a run needs and writes |
| `NOTES.md` | the frame's history and its honest limits |
| `REUSE.md` | what the doorway method transferred here and what only looked like it had |
