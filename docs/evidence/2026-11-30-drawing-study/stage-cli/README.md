# Stage-floor tooling

[`draw-stage-floor.patch`](draw-stage-floor.patch) is the exact integrated `scripts/draw.py` diff against public commit `93cd64d48a1ee744a7c1baf628f56e6ea2aa590b`. The patch touches only `scripts/draw.py`. It includes named stage registers, strict exits, and separate checks for the recorded Git blob and on-disk raster. It does not publish a stage floor or alter the finished register.

| File | SHA-256 |
|---|---|
| Patch | `dffdf83936aeacfd52bba8874fcc22ba995447c457347b0936f97a5bdd8a4fa0` |
| Patched `scripts/draw.py` | `2599847105a5d89bf44a7220ae354b3921a9bdd6ac4074659e821271e33d9220` |
| Waist source PNG | `01e58232b11c30a77c53436566bfc4d8720604a70ef8705da67e41f9587da4f4` |
| Public reference `image.jpg` | `322ad77c0cfd28fa040c625c55c592a54b3052ac4bea61fc31d967d8acff81fb` |

## Replay

Use Git 2.35+ and Python 3.11+ with NumPy and `opencv-python-headless` already installed (in a virtual environment: `python -m pip install numpy opencv-python-headless`). The kit directory needs to be writable for temporary files. From the `learn_draw` checkout root:

```sh
python docs/evidence/2026-11-30-drawing-study/stage-cli/verify.py
```

The default locates the repository from the script, so it also works by absolute script path from another directory. For a detached kit, point it to a local checkout or bare Git cache:

```sh
python /path/to/stage-cli/verify.py --repo /path/to/learn_draw
```

[`verify.py`](verify.py) reads the pinned Git snapshot, not the selected repository's working files, branch, or index. It makes a disposable sparse checkout under `.tmp` using the local object store, checks and applies the frozen patch, then runs the real PNG CLI. It creates a temporary local commit containing only the waist raster for the tracked-file cases and deletes the replay checkout afterward. It has no remote, allows no Git transports, and does not install anything. No Chromium, working-tree cleanup, or network is needed for replay.

A shallow checkout is sufficient if the pinned snapshot is cached. If the commit or required objects are missing (for example in a filtered clone), use another local repository that has them, or manually prepare a new, unfiltered bare cache when online:

```sh
git init --bare --object-format=sha1 /path/to/stage-cli-cache.git
git -C /path/to/stage-cli-cache.git fetch --depth=1 --no-filter \
  https://github.com/ZisIsNotZis/learn_draw.git \
  93cd64d48a1ee744a7c1baf628f56e6ea2aa590b:refs/heads/stage-cli-base
python /path/to/stage-cli/verify.py --repo /path/to/stage-cli-cache.git
```

For manual CLI use, apply the patch from a clean checkout root at the public base. `baseline <waist-png> --ref image.jpg --stage waist` records the local stage and `check <waist-png> --ref image.jpg --stage waist --strict` checks it (both subcommands via `python scripts/draw.py`). Omitting `--stage waist` from `check` selects the separate finished floor.

## Evidence

[`waist-stage-source.png`](waist-stage-source.png) is not a new render or the independently owned figure. It is the original raster from local commit `5b8b1f7e3961c79d0834ceb942da62f3d0c6fc0d`, path `.scratch/35-r1-articulated-study/evidence/A-full-figure-waist-r1/artwork.png`, Git blob `34e26ddd1f07f11e2af6286e2369921cb72c8922`. It matched the historical manifest digest, the on-disk historical stage copy and both digests in the [historical register](waist-historical-register.json). The replayed [CLI register](waist-cli-register.json) has the same PNG digest and all five historical metrics. Both JSON files are raw receipts: their path placeholders are informational. Generate the local register anew rather than copying the receipt.

| Case | Strict exit | Observed behavior |
|---|---:|---|
| Local and tracked waist positive | 0 | Stage pass names the waist register and on-disk digest |
| Only on-disk raster swapped | 1 | Disk mismatch rejected even though the committed byte copy still verifies |
| Tracked raster deleted (`H`) | 1 | Missing materialized raster is rejected |
| Raster excluded by sparse checkout (`S`) | 0 | Metrics compared; receipt explicitly says no raster is present |
| Local untracked raster missing | 1 | Unknown is not a skip |
| Public finished PNG run as a waist draft | 1 | Beaten stage floor reports edge F1 and recall regressions |
| Same waist draft without `--stage` | 1 | Separate finished-floor regressions; finished register bytes unchanged |
| No `--ref` | Stage 1 / finished 0 | Stage cannot be measured; finished gate says not applicable, not pass |

See the [CLI transcript](cli-verification.txt) for exact commands and receipts. `H` and `S` describe the index at check time; they are not proof of a checkout's lifetime history. A strict pass is a metrics receipt, not a verdict on the drawing.
