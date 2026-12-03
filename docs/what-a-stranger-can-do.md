# Open a drawing, then try the tools

**No setup to view:** open the [R4 gallery](evidence/2026-11-30-r4-gallery/README.md) for three drawings. To build and revise your own small SVG, start with the [rigid-part guide](evidence/2026-11-30-author-loop/GUIDE.md). From the repository root, with Python ≥ 3.11 and `uv` installed:

```bash
uv venv .venv && uv pip install --python .venv/bin/python -e .
scripts/check-env && scripts/draw --help
```

The checkout does not contain `.venv`. `scripts/check-env` returns **2 (`no interpreter`)** or **3 (`missing Python dependencies`)** with setup guidance; **0** means the Python imports work, not that any rendering backend is installed.

| What you can do | What this does not establish | Evidence |
|---|---|---|
| Open the shipped art and compile named parts from YAML to SVG without Chrome | Viewing the shipped PNG does not verify how it was generated; the SVG exercise does not grade the drawing | [Gallery](evidence/2026-11-30-r4-gallery/README.md), [guide](evidence/2026-11-30-author-loop/GUIDE.md) |
| Run the eight geometry checks for #4516 | Not a universal separation threshold, nor a visual acceptance test | [#4516](../.scratch/4503-gauge-boundary/README.md); prior audit matched 8/8 expected exit codes |
| Replay #4482's SVG, geometry gates and negative control | **PNG replay not verified**: the Chrome step needs `CHROME_HEADLESS_SHELL` | [#4482](../.scratch/4482-cotter-front/README.md); prior audit ran all but the PNG comparison successfully |
| Replay #4517 with the documented NumPy environment | Reproduces the experiment, including four designed red outcomes; does not endorse or install the tie-break change | [#4517](../.scratch/4517-tiebreak-normal/README.md), `REPLAY VALID` (8/8) |
| Find interpreter setup on the audited entry pages | This is documentation coverage, not a replay certificate for the other 16 original hits | At `f637bcb1e`, the token scan counted **61 README files / 26 references to `.venv/bin/python` / 17 without a recognized remedy**. All 17 received option **(b)**; two more pages (`3586-edit`, `3609-pond-edit`) that presumed an existing environment received the same check. Option **(a)**: 0. Eight packages also had their README hash and, where recorded, size updated. |

Probes outside the main #4517 replay were not a full package audit: on this host the door verifier matched its PNGs but not its SVG bytes; the haul verifier did not match either file; the pond verifier stopped at an SVG hash mismatch. No artwork, renderer, or replay verdict was changed to make those checks pass.
