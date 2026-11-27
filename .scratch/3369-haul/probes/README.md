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
| `enclosure_test.py` | numpy, PIL | nothing | **the slice's claim.** TEST 3 = rows where skin has pale on both sides (14 at A, 6 at B on r9). Target for a fix is 0/0. TEST 1 in the same file is a documented false negative. |
| `hand_crops.py` | PIL | `hand-notes/hand{A,B}-8x.png` (overwrites the shipped crops, byte-identically) | regenerates the two README crops |
| `crop_rail_r9.py` | PIL | `OUTDIR` (default `./look/r9final`) | the rail's lower end at 5× |
| `measure_r9.py` | numpy, PIL | nothing | r8 vs r9: sag, trunk lean, the both-sides and between-digits counts side by side |
| `measure_grip_budget.py` | numpy, PIL | nothing | how much of the load's thickness is still visible at each grip |
| `measure_grips.py` | numpy, PIL | `OUTDIR/grip-measure.json` | skin over face / band / bare background, in the load's own (tilted) frame; give it a directory containing `artwork.png` |

`enclosure_test.py`, `measure_r9.py`, `measure_grip_budget.py`, `measure_grips.py` and
`crop_rail_r9.py` now resolve the slice from `__file__`, not from an absolute path — that was a real
defect in the published commit and is what this note exists to stop happening again. `measure_grips.py`
also used to traceback on a missing argument; it now prints its usage and exits 2.

One side effect to know about: `measure_grips.py` imports `haul.world` (it measures in the load's own
tilted frame), so it leaves `haul/__pycache__/` inside the slice — apart from the output you name, that
is the only thing any probe writes. Run it with `PYTHONDONTWRITEBYTECODE=1` if you want the checkout to
stay byte-clean. Nothing else here writes into `evidence/`, and `hand_crops.py` reproduces the shipped
crops byte-identically rather than replacing them with different ones.

## Historical — number records, not instruments

These were built to answer one question during one revision and are only meaningful inside the author's
`look/` tree. `readers/` has the reads; `NOTES.md` has the outcome. Running them here will either fail
for a missing `look/` path or write into a directory nobody else has.

`probes/r2-r5/` is thirteen of these. All thirteen were run from an extracted commit at `/tmp`: eleven
raise (missing `look/` inputs, or arguments they never had), `look_drop.py` exits 2 and `view.py` prints
its usage. Only `tube.py` exits 0 and is genuinely re-runnable — it computes the fillet's geometry from
numbers in the script.

| script | status in a foreign checkout |
|---|---|
| `r2-r5/tube.py` | **runs**, exit 0, writes nothing |
| `r2-r5/*` (twelve others) | fail; each expects `look/` crops or file arguments from the author's session |
| `r9try.py` | variant builds: copies sources into `look/r9work/NAME/`, patches numbers, builds there |
| `r9pose.py` | same pattern, for pose trials (hip, lean) |
| `r9shadow.py` | same pattern, for the cast-shadow experiment that never shipped |

The hard-coded `ROOT = /mnt/d/vibe/learn_draw` in `r9try.py`, `r9pose.py` and `r9shadow.py` is left as it
was on purpose: rewriting it would suggest these run elsewhere, and they do not. If one of their numbers
is ever needed again, port the measurement, not the script.

## What a re-check should look like

```bash
.venv/bin/python .scratch/3369-haul/verify.py            # are the bytes what the source builds?
.venv/bin/python .scratch/3369-haul/probes/enclosure_test.py   # does any hand enclose the edge? (14/6)
```

Those two answer different questions and neither substitutes for the other. `verify.py` would pass on a
frame with no hands in it at all.
