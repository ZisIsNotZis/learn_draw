# Independent replay

From the repository root, using the checkout that ships this evidence:

```sh
bash docs/evidence/2026-11-30-stapler/replay.sh
```

The script locates the kit relative to itself. It needs Git, the normal `scripts/draw` dependencies, and a local Chrome headless shell (set `CHROME_HEADLESS_SHELL` as described in the root README if needed). It verifies `study.bundle` in an empty Git repository and fetches only the two tags over the local file protocol. It writes to a fresh ignored `.tmp` directory and removes it on exit; it does not change the evidence files or require network access.

| Tag | Restored Git commit |
| --- | --- |
| `before` | `4ccdb732b5d6c1b3875968be86187074b5358971` |
| `after` | `50e3b2c547fd269854d2e63b386a1decc3cb0403` |

**Observed result (exit 0):** For each tag, the restored YAML, the SVG from `scripts/draw assemble`, and `draft-fullres.png` from `scripts/draw check` without `--ref` matched the archived files byte for byte. Outside the literal `parts.upper_arm.tip` (`19` → `5`), the YAML bytes were unchanged.

From the restored `before`, `scripts/draw assemble … --compare-tip upper_arm 2 5 8 12 19 -o poses.svg` reproduced `poses.svg` byte for byte. Each embedded panel also matched a separate ordinary `assemble` run made by changing just that tip literal. The SVG comparison ignored only sheet placement/clipping, per-panel ID prefixes, and XML formatting. `poses.png` is for reading, not a replay check.

PNG byte equality was observed with Google Chrome for Testing `149.0.7790.0` and isolated config/cache/temp directories. Expect byte-identical PNGs only with the same rendering environment; this does not establish portability across browser builds or platforms. This was a restoration check, not a visual judgment.


The final script at the documented location also exited 0 when invoked by absolute path with `/tmp` as the working directory. The ordinary guide example built successfully with the option. `test_assemble.py` passed all 4 tests in the published test suite, and `test_vector_visibility.py` passed all 16 with the same local browser configured. The broader visibility-oracle discovery was not green: this checkout lacks `.scratch/23-visibility-integration/work/cases-fine-current.json`, a separate historical fixture.
