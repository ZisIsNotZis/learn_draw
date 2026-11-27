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

That command answers exactly one question — **is the shipped PNG what this source builds?** — and it
cannot answer any other: the artefact it compares is the one under discussion. The claim this slice
exists to publish is a **separate measurement on the shipped PNG**, with its own command:

```bash
.venv/bin/python .scratch/3369-haul/probes/enclosure_test.py
```

Run both. `verify.py` passing says the bytes are real; `enclosure_test.py` says what is in them. A green
`verify.py` with nobody reading the pixels would certify a picture nobody has looked at.

The only lines to read from the second command, on r9:

```
TEST 3 A: rows where skin has pale on BOTH sides = 14
TEST 3 B: rows where skin has pale on BOTH sides = 6
```

Non-zero at both hands **is** the defect, and **0 at both** is the target any future revision has to
reach — that is the one number a fix must move. Ignore TEST 1 in the same file: it returns 0 either way,
because it asks whether pale sits *between* skin in a row, and a grip does not have to look like that.
Most readers of r7/r8 phrased it that way and it was wrong; the header says so, and it is kept for
that reason.

**Some probes in `probes/` are history, not instruments.** They were run in the author's working tree,
write into a `look/` directory that is not in this repository, and used to hard-code
`/mnt/d/vibe/learn_draw` — so from any other checkout they fail or read the wrong tree. `probes/README.md`
splits the directory into *runnable here* (the two commands above, plus four measurement probes) and
*historical, kept because the docs quote their numbers* (`r9try.py`, `r9pose.py`, `r9shadow.py`).
Nothing in the claims above depends on a historical probe being re-runnable.

![the frame](evidence/r9/artwork.png)

## The shipped frame

`evidence/r9/` — SVG `83132d34…`, PNG `006b8845…`, 55,596 B, 640×700, 82 pieces, 2,051 faces, 119
visible depth-resolved paths. Rendered by `vendor/limb.raster` (librsvg-2 → cairo); a browser was
never involved and none is claimed.

**What it shows:** two figures, one on a landing and one two steps down, sharing one long pale load.
**What it does not show, and this is the slice's finding:** a hand that encloses the edge. Measured on
the shipped PNG, the load's pale face is visible on **both sides** of the skin in 14 rows at A and 6 at
B — each hand is painted on the load's flat face with the load continuing past it, so there is no edge
under its digits.

**Readers, counted the same way in every file here:** **19 blind reads of nine revisions, by 16 reader
agents.** Eleven reads cover r0–r4 — three readers read two revisions each (b and c read r0 and r4, g
read r2 and r4); **r5 has never been read**, because it was the answer to the r4 reads and not a
revision they judged; eight reads cover r6–r9. `readers/` ships the r6–r9 eight verbatim,
`READERS-ON-THE-FRAME.md` indexes all nineteen and quotes the r6–r9 eight, and `NOTES.md` summarises
the earlier eleven. There is no r10.

One distinction that matters for how much the count is worth: **the r6–r9 eight were each asked whether
a hand encloses the edge, and all eight said no with measurements.** The earlier eleven were asked about
material, the stair and who stands where; three of them (h on r3, b on r4, and partly a on r0) measured
the same grip failure without being asked, the others never put the question. "Eight asked and eight
said no" is the reproducible claim; the nineteen is the size of the archive, not a vote.

A's hand at 8×. At y=262 the load's side band occupies x 95–98, A's skin runs x 101–119, and the load's
face resumes at x 122 and continues to the far end — pale on both sides of the hand, which is only
possible if the hand is drawn on the face rather than across the silhouette:

![A's hand, 8×](hand-notes/handA-8x.png)

Both crops are regenerable from the shipped PNG with `probes/hand_crops.py`. The 49 MB `look/`
working directory is not shipped; the reason for every change it produced is in `NOTES.md`.

## The revisions

Ten frames. r1–r4 and r6–r9 each answer a named finding from a blind read; r0 is the first build and
r5 is the answer to r4's reads (never read itself). Only the last one is what the source builds; the rest are kept because reports quote their coordinates and `verify.py` checks each one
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
| `readers/{j,k,l,m,n,p,q,r}/READ.md` | the eight blind reads of r6–r9, verbatim, one PNG each |
| `probes/` | the scripts behind the numbers quoted here; `probes/README.md` separates the ones that run in a fresh checkout from the historical ones |
| `READERS-ON-THE-FRAME.md` | reader claim → what it caused, and the two findings that survived four rounds |
| `REBUILD.md` | the entry, the hashes, what a run needs and writes |
| `NOTES.md` | the frame's history and its honest limits |
| `REUSE.md` | what the doorway method transferred here and what only looked like it had |
