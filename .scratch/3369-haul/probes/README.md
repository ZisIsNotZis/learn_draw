# Probes — what still runs, and what is a record

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

Two kinds of script live here, and the difference matters when you check this slice out from a
different path than the author's. **Runnable** probes read the shipped PNG (`evidence/rN/`) and write
either nothing or a file you name. **Historical** probes were run inside the author's working tree; they
write into a `look/` directory that is deliberately **not** in this repository (49 MB of trials), and
three of them used to hard-code `/mnt/d/vibe/learn_draw`. From any other checkout they either fail or,
worse, quietly read the author's tree. They are kept because the docs quote their numbers — treat them
as the notebook a number came from, not as an instrument you can re-run. A probe listed as
historical is not a probe whose *exit status* is a verdict: some of `r2-r5/` exit 0 and write into
`look/`, which is why the section below gives measured exit codes rather than an adjective.

Everything below was tested by extracting this commit with `git archive` to `/tmp` and running each
script from that foreign path with `.venv/bin/python`.

## Runnable — check these

| probe | needs | writes | what it decides |
|---|---|---|---|
| `hand_support.py` | numpy, PIL | nothing | **the r14 criterion.** Per hand-sized skin component: `on_face` (load above *and* below — laid on the surface) vs `supported` (load above, none below — the object rests on the hand) and how far the hand's lowest pixel sits below the load's silhouette. r13 A 264/153, B 288/256; **r14 and r15 A 0/115, B 0/194** (identical — r15 moves no hand). Run over
all sixteen revisions it is the honest statement of the slice's central claim: A carries the on-face
signature in r0–r13, B in r4–r13 (B reads 0 in r0–r3), and r14–r15 are the first revisions where
neither hand has a single on-face pixel. Use this for r14 and later; `edge_seen`/`band_below` describe a hand hooked OVER the edge and necessarily read 0 on an under-carry hand |
| `edge_seen.py` | numpy, PIL, `haul.world` | nothing | **the grip claim.** Per column across each grip, against the slab's own drawn edge: is the edge stroke visible *through* the hand, **cut by skin with band colour still outside it** (the hook — the only state that reads as holding), or not legible at all. On r13: A 6 visible / **9 hook** / 5 hidden of 20 columns; B 1 / **12** / 11 of 24 |
| `band_below.py` | numpy, PIL | nothing | after the hand, does the load's darker side band still show along the same columns? A 15/21 (71%) · B 14/26 (53%) on r13. This is the probe behind REBUILD's table; before r13 that table came from a script nobody shipped |
| `enclosure_test.py` | numpy, PIL | nothing | **withdrawn as a criterion**, still here because documents quote its numbers. TEST 3 counts rows with pale face on both sides of the skin (14 at A, 6 at B on r9) — but the slab runs *along* the row, so it counts "the load extends past the hand" and returned 0 on six revisions the docs themselves called grip failures. Its header says so. Do not use it to judge a fix |
| `hand_crops.py` | PIL | `hand-notes/hand{A,B}-8x.png` (overwrites the shipped crops, byte-identically) | regenerates the README crops |
| `crop_rail_r9.py` | PIL | `OUTDIR` (default `<slice>/look/r9final`, resolved from `__file__`, not cwd) | the rail's lower end at 5× |
| `measure_r9.py` | numpy, PIL | nothing | r8 vs r9: sag, trunk lean, the both-sides and between-digits counts side by side |
| `measure_grip_budget.py` | numpy, PIL | nothing | how much of the load's thickness is still visible at each grip |
| `measure_grips.py` | numpy, PIL | `OUTDIR/grip-measure.json` | skin over face / band / bare background, in the load's own (tilted) frame; give it a directory containing `artwork.png` |

`edge_seen.py`, `band_below.py`, `enclosure_test.py`, `measure_r9.py`, `measure_grip_budget.py`,
`measure_grips.py` and `crop_rail_r9.py` resolve the slice from `__file__`, not from an absolute path — that was a real defect
in an earlier commit and is what this note exists to stop happening again. `measure_grips.py` also used
to traceback on a missing argument; it now prints its usage and exits 2.

One side effect to know about: `measure_grips.py` and `edge_seen.py` import `haul.world` (they measure
in the load's own frame), so they leave `haul/__pycache__/` inside the slice. `measure_grips.py` **also
writes `grip-measure.json` into the revision directory you pass it** — including `evidence/rN/`. That is
the one runnable probe that can dirty a frozen revision; delete the JSON afterwards, or point it at a
copy. Everything else writes only the crop output you name — so the accurate statement is "nothing here
writes into `evidence/` **except** `measure_grips.py`, and that one only because you pointed it there",
which is what these lines said incorrectly until r14. Run them with `PYTHONDONTWRITEBYTECODE=1` if you
want the checkout to stay byte-clean. `hand_crops.py` reproduces the shipped crops byte-identically
rather than replacing them with different ones.

## Historical — number records, not instruments

These were built to answer one question during one revision and are only meaningful inside the author's
`look/` tree. `readers/` has the reads; `NOTES.md` has the outcome.

`probes/r2-r5/` is thirteen of these, and **their exit codes depend on the working directory, not on the
checkout** — measured on an extracted copy of this slice that has its own `evidence/` and no `look/`:

| script | run from the slice root | run from `probes/r2-r5/` |
|---|---|---|
| `tube.py` | exit 0, writes nothing | **exit 0**, writes nothing |
| `look_more.py`, `look_r2.py` | **exit 0 — and write 7 PNGs into `look/`** (`A-body`, `B-body`, `arm-B`, `end-A`, `end-B`, `grip-A`, `wedge`) | exit 1 |
| the other ten | exit 0 | exit 1 (`look_drop.py` exit 2, `view.py` prints its usage) |

The earlier version of this table said "eleven raise" from a foreign path and that `look_more.py` and
`look_r2.py` were among the failures. Both statements were wrong in the way that matters: from the slice
root — the cwd anyone would actually use — **all thirteen exit 0 and two of them litter `look/`**. The
only probe here that is genuinely re-runnable is `tube.py`, which computes the fillet's geometry from
numbers in the script and needs no files at all.

| script | status in a foreign checkout |
|---|---|
| `r9try.py`, `r9pose.py`, `r9shadow.py` | **exit 0 and write into the author's tree.** They do **not** resolve their root from `__file__`: each sets `ROOT` to the original absolute checkout path literally (`r9try.py:29`, `r9pose.py:31`, `r9shadow.py:32`), so from a foreign checkout they read *that* tree and copy sources into `look/r9work/NAME/` under it — silent success, output somewhere you did not choose. This row said the opposite until r14; the note at `:27-28` was right and the row contradicted it |

Two earlier versions of this table said the three `r9*` scripts "fail" from a foreign checkout, and that
was false in the direction that matters: they succeed silently and leave output behind. The `r2-r5` row
was wrong in the same direction. Both were caught by independent docs audits (`DOCS-CHECK.md` in that
reader's directory, and the r15 pass that re-ran all thirteen) and the measurements above are from the
r15 pass, run in a disposable copy so nothing was written into this slice.

They are kept because the docs quote their numbers. If one of those numbers is needed again, port the
measurement into a probe that takes a revision argument — do not run these inside the slice: the `r9*`
three create `look/r9work/` here, and `look_more.py` / `look_r2.py` write seven PNGs into `look/` when
run from the slice root.

## What a re-check should look like

```bash
.venv/bin/python .scratch/3369-haul/verify.py                   # are the bytes what the source builds?
.venv/bin/python .scratch/3369-haul/probes/hand_support.py evidence/r13 evidence/r15  # under, or on the face?
.venv/bin/python .scratch/3369-haul/probes/edge_seen.py evidence/r13   # what edge does a reader see? (r0-r13)
```

Those two answer different questions and neither substitutes for the other. `verify.py` would pass on a
frame with no hands in it at all; `edge_seen.py` says what the pixels show and not whether a person reads
it as holding. Neither replaces a blind read.
