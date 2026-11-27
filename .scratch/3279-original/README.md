# #3279 — two plates, one builder

Two drawings made by code: `out/plate1.png` ("Unloading") and `out/plate2.png` ("The ledge"), each with
the SVG it was rendered from. The full account, the independent readings and the digests are in
`RESULT.md`; the acceptance line written *before* any image existed is `PROTOCOL.md`.

## Check the delivery — one command, read-only

```sh
python3 verify.py                                    # this interpreter must be able to import numpy
PYTHON=/path/to/python python3 verify.py             # name a different rebuild interpreter explicitly
```

This is the acceptance entry. It reads `out/` exactly as committed and **writes nothing anywhere**: the
tree is byte-identical before and after (no temp dirs left behind, no `__pycache__`, no `check*/`). Run it
in a plain clone; it needs `limb.py` and the two plate files here, plus the repository's depth engine
at `scripts/vector_visibility.py` (found through `limb.py`, and looked for beside this file only when
it has been copied out of the repository). Nothing else is imported.

`python3`, not `python`: a stock Debian/Ubuntu install ships no `python` command, and this file has no
shebang, so the shorter line fails before the gate starts.

Two interpreters are involved and the second is the one that matters: `verify.py` itself is standard
library only, but it drives `plate1.py`/`plate2.py` in a subprocess. `PYTHON` names that subprocess
interpreter; by default it is the interpreter that ran `verify.py`. If it cannot import numpy or load
librsvg, the run stops with that sentence — not with a plate-shaped failure.

It makes four claims and exits non-zero on any of them:

1. **Complete** — all four artifacts exist and are non-empty: `plate1.png`, `plate1.svg`, `plate2.png`,
   `plate2.svg`. A missing file is `MISSING out/plate2.png` and a failure, never a skip.
2. **Stable** — each plate builds twice in a temporary directory and the PNG *and* SVG bytes match.
3. **Identical to the shipped drawing** — per format, `holds` or `DIFFERS` against the committed bytes.
4. **No authored paint order** — every visible face comes from the depth engine.

## Regenerate the drawings — a different command

```sh
./build.sh                # rebuild into ./out         (executable bit: 100755)
./build.sh --outdir DIR   # rebuild elsewhere; ./out stays untouched
bash build.sh             # same thing, if the checkout lost the executable bit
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
