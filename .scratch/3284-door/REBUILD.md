# REBUILD

The shipped frame is **`evidence/r32/`** — SVG `6ab48808…`, PNG `23a79a85…`, 470×760, 117 pieces,
2,425 faces, 168 visible depth-resolved paths, no strokes, no clip, no paint order.
The rejected follow-up is **`rejected/r34/`** — SVG `e64b306b…`, PNG `c24fce10…`, 117 pieces,
2,461 faces.

## Run it

From the repository root, one line:

```bash
.venv/bin/python .scratch/3284-door/build-door.py --out /tmp/door-rebuild
```

Or from inside this directory. The venv is at the **repository root**, two levels up:

```bash
cd .scratch/3284-door
../../.venv/bin/python build-door.py --out /tmp/door-rebuild
```

To rebuild the rejected frame, run the copy of the entry point kept with its source:

```bash
.venv/bin/python .scratch/3284-door/rejected/r34-src/build-door.py --out /tmp/r34
```

**Needs:** `.venv/` at the repo root with `numpy`; the PNG additionally needs librsvg-2, cairo and
gobject-2.0 on the loader path (they are, on this host), reached through `ctypes`.
**Does not need:** a browser, a network, or any image file — the build reads no image.
**Writes:** `artwork.svg`, `artwork.png`, `build-report.json` into `--out`, and nothing inside this
directory.

To make the venv from a clean checkout, offline, using the local uv cache:

```bash
uv venv .venv --python 3.11 && uv pip install --offline numpy
```

## The check, in one command

```bash
.venv/bin/python .scratch/3284-door/verify.py
```

Builds the shipped frame in place and from a source-only copy in an empty temporary directory, builds
the rejected frame from `rejected/r34-src/`, compares both SVG/PNG pairs and every
`build-report.json` field against what is committed, prints `MATCH`/`DIFFER` per item and
`PASS`/`FAIL`, and exits 0 only on a full match. Its negative control: replace
`evidence/r32/artwork.svg` with any other SVG and it prints `DIFFER` and exits 1.

Last run from a clean worktree at the published base commit `69e13c1`, with a venv built offline:

```
PASS  — the source rebuilds evidence/r32/ and rejected/r34/ byte for byte   (exit 0)
MATCH  artwork.svg / artwork.png  shipped frame, from this directory
MATCH  artwork.svg / artwork.png  shipped frame, from a source-only copy in an empty directory
MATCH  artwork.svg / artwork.png  rejected frame, from rejected/r34-src/
       117 pieces, 2425 faces, 168 visible paths, [470, 760]
```

## The hashes

```
6ab488081a51b42ee4d6b6f61eaeebd3bb3a835968e9fc35aa609f3bf43e3e19  evidence/r32/artwork.svg
23a79a852e720c740b1804382c1685f0e1197a3b9c63ff6d11d1d73d42796cc3  evidence/r32/artwork.png
e64b306b9eeb68f7f9f63cfd79817ca63ef9bedb47ea9de80e590647feb754be  rejected/r34/artwork.svg
c24fce109c8d92f9ea5efa6311c77bd3ad615b11d31e0d9857a48e22f99e44f0  rejected/r34/artwork.png
```

- The PNGs come from `limb.raster` = librsvg-2 → cairo. **No browser involved.**
- The source-only run is the one that matters for isolation: the build was copied to an empty
  directory with no `evidence/`, no `__pycache__` and no committed pictures, and it still produced
  the identical pair. Nothing committed feeds back into the build.
- The shipped and rebuilt PNGs differ only if the rasteriser differs: the same SVG through Skia will
  not be byte-identical to this one (a project-wide fact, not this picture's).

`evidence/r32/build-report.json` records the counts and the contact measurements the drawing code is
supposed to guarantee: both of B's hands on the chair rail at y=89 cm; the opening at x −159…−101 cm;
A's fingers 0.5 cm from the knob centre and 1.0 cm below its axis; the two figures 65 cm apart at the
hip. **Read it as a claim, not a check** — r25 shipped with the knob missing from the renderer while
this file went on reporting `a_knob_x_cm` (see `READERS-ON-THE-FRAME.md` §9). The crops are the check.

## Provenance of the vendored engine

`vendor/vector_visibility.py` is byte-identical to `scripts/vector_visibility.py` at the base commit;
`vendor/limb.py` is byte-identical to `.scratch/3279-original/limb.py`. Both hashes are verified in
`vendor/PROVENANCE.md` and can be re-checked with `git show 69e13c1:scripts/vector_visibility.py |
sha256sum`. They are copies, not imports, so this directory builds with the project's `scripts/`
nowhere on the path.
