# Probes — what still runs, and what is a record

Two kinds of script live here, and the difference matters when you check this slice out from a
different path than the author's. **Runnable** probes read the shipped PNG (`evidence/rN/`) and write
either nothing or a file you name. **Historical** probes were run inside the author's working tree; they
write into a `look/` directory that is deliberately **not** in this repository (49 MB of trials), and
three of them used to hard-code `/mnt/d/vibe/learn_draw`. From any other checkout they either fail or,
worse, quietly read the author's tree. They are kept because the docs quote their numbers — treat them
as the notebook a number came from, not as an instrument you can re-run.

Everything below was tested by extracting this commit with `git archive` to `/tmp` and running each
script from that foreign path with `.venv/bin/python`.

## Runnable — check these

| probe | needs | writes | what it decides |
|---|---|---|---|
| `edge_seen.py` | numpy, PIL, `haul.world` | nothing | **the grip claim.** Per column across each grip, against the slab's own drawn edge: is the edge stroke visible *through* the hand, **cut by skin with band colour still outside it** (the hook — the only state that reads as holding), or not legible at all. On r13: A 6 visible / **9 hook** / 5 hidden of 20 columns; B 1 / **12** / 11 of 24 |
| `band_below.py` | numpy, PIL | nothing | after the hand, does the load's darker side band still show along the same columns? A 15/21 (71%) · B 14/26 (53%) on r13. This is the probe behind REBUILD's table; before r13 that table came from a script nobody shipped |
| `enclosure_test.py` | numpy, PIL | nothing | **withdrawn as a criterion**, still here because documents quote its numbers. TEST 3 counts rows with pale face on both sides of the skin (14 at A, 6 at B on r9) — but the slab runs *along* the row, so it counts "the load extends past the hand" and returned 0 on six revisions the docs themselves called grip failures. Its header says so. Do not use it to judge a fix |
| `hand_crops.py` | PIL | `hand-notes/hand{A,B}-8x.png` (overwrites the shipped crops, byte-identically) | regenerates the README crops |
| `crop_rail_r9.py` | PIL | `OUTDIR` (default `./look/r9final`) | the rail's lower end at 5× |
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
copy. Everything else writes only the crop output you name. Run them with `PYTHONDONTWRITEBYTECODE=1` if you
want the checkout to stay byte-clean. Nothing here writes into `evidence/`, and `hand_crops.py`
reproduces the shipped crops byte-identically rather than replacing them with different ones.

## Historical — number records, not instruments

These were built to answer one question during one revision and are only meaningful inside the author's
`look/` tree. `readers/` has the reads; `NOTES.md` has the outcome.

`probes/r2-r5/` is thirteen of these. All thirteen were run from an extracted commit at `/tmp`: ten
raise (missing `look/` inputs, or arguments they never had), `look_drop.py` exits 2 and `view.py` prints
its usage. Only `tube.py` exits 0 and is genuinely re-runnable — it computes the fillet's geometry from
numbers in the script.

| script | status in a foreign checkout |
|---|---|
| `r2-r5/tube.py` | **runs**, exit 0, writes nothing |
| `r2-r5/*` (twelve others) | fail; each expects `look/` crops or file arguments from the author's session |
| `r9try.py`, `r9pose.py`, `r9shadow.py` | **exit 0 and write into whichever tree they are in.** They resolve their root from `__file__`, not from a hard-coded path, and copy sources into `look/r9work/NAME/` before building there |

An earlier version of this table said the three `r9*` scripts "fail" from a foreign checkout, and that
was false in the direction that matters: they succeed silently and leave output behind. It was corrected
by an independent docs audit (`DOCS-CHECK.md` in that reader's directory) that ran each one from an
extracted commit and recorded the exit codes. Two further corrections from the same audit are in this
file and in `README.md`: the count of probes that used to hard-code an absolute path, and the claim that
nothing but a named output gets written.

They are kept because the docs quote their numbers. If one of those numbers is needed again, port the
measurement into a probe that takes a revision argument — do not run these inside the slice, because they
will create `look/r9work/` here.

## What a re-check should look like

```bash
.venv/bin/python .scratch/3369-haul/verify.py                   # are the bytes what the source builds?
.venv/bin/python .scratch/3369-haul/probes/edge_seen.py evidence/r13   # what edge does a reader see?
```

Those two answer different questions and neither substitutes for the other. `verify.py` would pass on a
frame with no hands in it at all; `edge_seen.py` says what the pixels show and not whether a person reads
it as holding. Neither replaces a blind read.
