# Entry audit record (slices #4545, #4600, #4609)

> **Historical entry-audit record, not project acceptance.** The earlier completion claim was not accepted. The public entry, current evidence, and remaining limits are in [Open a drawing, then try the tools](docs/what-a-stranger-can-do.md). Paths under `.scratch/4609-entry-audit/` below refer to local audit records.

## The goal

> Every drawing's **readability** must be confirmable or refutable by a reader who has
> not seen the notes; and a claim that "the drawing itself is unreadable" must come with
> a quantified root cause.

## What is closed

| Slice | Result | Entry point |
|---|---|---|
| **#4545** | Final wording and number corrections applied on `#4562`; `measure_all.py` now exits 0 / 1 / 2 (REPLAY VALID / REPLAY INVALID / partial), and the published range is unified to **32–220**. Received. | `evidence/4517-tiebreak-normal` |
| **#4600** | The **published** commits were correct but this workspace's local refs and on-disk slices lagged. Re-aligned to `c03049f2` / `f637bcb1e`, restored both slices from clean exports, and verified **34/34 and 33/33 blobs equal, 0 diff, 0 missing**; re-ran §6's 12 scripts (**12/12 exit codes as expected**, logs byte-identical). Received. | `git ls-remote --heads origin` |
| **#4609** | Audited whether a reader following each pack's README actually reaches its verifier. `#4516` 8/8 exit codes reproduce (`VERDICT_EXIT=0`); `#4482` passes except the PNG step, which needs the `CHROME_HEADLESS_SHELL` its README documents; `#4517`'s README hardcodes an uncommitted `.venv/bin/python`, so a clean export returns **exit 127** — yet with a numpy interpreter the same script prints **`REPLAY VALID`, 8/8 steps**. Package sound, entry point not self-contained. | `python3 .scratch/4609-entry-audit/scan.py` |

## Evidence

- `.scratch/4609-entry-audit/ENTRY-AUDIT.md` — entry-point audit: method, per-pack receipts, my own three errors, and the measured fix.
- `.scratch/4609-entry-audit/scan.py` — reproducible scan: `readmes_scanned=61 refs_venv=26 no_remedy=17`.
- Prior slices keep their own packs (`.scratch/4503-gauge-boundary/`, `.scratch/4517-tiebreak-normal/`, `.scratch/4482-cotter-front/`).

All entry-point claims above were produced in `git archive` exports of the delivered commits,
**not** in the working tree, which carries unrelated uncommitted edits.

## Consequential limits — read these with the results

1. **`#4482`'s PNG step is unverified here.** No Chrome on this host. I do **not** claim it passes.
2. Of the 17 READMEs that invoke `.venv/bin/python` without a remedy, **only `#4517` was
   actually run.** For the other 16 this record asserts a *documentation* gap, not that
   they fail.
3. **`scan.py` is a token-based heuristic.** It was wrong twice before it was right: scoped
   to 10 packs it reported "only one"; a remedy regex missing `PY=`/`${PY` inflated the count
   to 21. The published 26/17 comes from the shipped script with an explicit token list.
4. `#4516` and `#4482` READMEs carry **stale commit comments** (`0b475ffd`, `c3c2315a`).
   Commands use `FETCH_HEAD`, so replay is unaffected; the comments mislead. `c3c2315a`
   predates that pack's own `README.md` and `verify.sh`.
5. No published pack (`c03049f2`, `f637bcb1e`, `c4ab0b92`) was modified in producing this record.

## Corrections to the repository description in #4609

- `master` is **behind** `origin/master` by 55 commits (reverse count 0), not ahead.
- `origin/master` itself carries **10** `docs/evidence/` packs; only the three most recent
  slice directories are absent from it.

## Next high-value step (needs authorization)

Apply §6.2 of `ENTRY-AUDIT.md` to `#4517`'s README: test interpreter existence and capability
separately, and add `127` to the exit-code table. A bare
`PYTHON=${PYTHON:-.venv/bin/python}` is **not** sufficient — it reports "lacks numpy" when the
interpreter simply does not exist.
