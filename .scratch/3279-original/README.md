# #3279 — two plates, one builder

Two drawings made by code: `out/plate1.png` ("Unloading") and `out/plate2.png` ("The ledge"), each with
the SVG it was rendered from. The full account, the independent readings and the digests are in
`RESULT.md`; the acceptance line written *before* any image existed is `PROTOCOL.md`.

## Check the delivery — one command, read-only

```sh
python verify.py        # or: PYTHON=/path/to/python verify.py
```

This is the acceptance entry. It reads `out/` exactly as committed and **writes nothing anywhere**: the
tree is byte-identical before and after (no temp dirs left behind, no `__pycache__`, no `check*/`). Run it
in a plain clone; it needs only `limb.py`, the two plate files and `vector_visibility.py` beside them.

It makes four claims and exits non-zero on any of them:

1. **Complete** — all four artifacts exist and are non-empty: `plate1.png`, `plate1.svg`, `plate2.png`,
   `plate2.svg`. A missing file is `MISSING out/plate2.png` and a failure, never a skip.
2. **Stable** — each plate builds twice in a temporary directory and the PNG *and* SVG bytes match.
3. **Identical to the shipped drawing** — per format, `holds` or `DIFFERS` against the committed bytes.
4. **No authored paint order** — every visible face comes from the depth engine.

## Regenerate the drawings — a different command

```sh
./build.sh                # rebuild into ./out
./build.sh --outdir DIR   # rebuild elsewhere; ./out stays untouched
```

`./build.sh --verify` runs the gate and then builds nothing, so it also leaves `out/` alone. It exists for
convenience; the gate is `verify.py`.

**Why the two are separate, in one sentence:** an entry that rebuilds *before* it checks can restore a
deleted plate and then report `PASS` on an incomplete set — which is exactly what this directory used to do,
and the failing evidence is recorded in `RESULT.md` under "Proven failure paths".

## Rebuild requirements

numpy, and librsvg-2 / cairo / gobject-2.0 for the raster step. `build.sh` picks the first interpreter that
can actually import numpy (`$PYTHON`, then a repo venv, then `python3`) and fails loudly rather than
assuming one has it. Nothing here is traced, sampled or generated from pixels.
