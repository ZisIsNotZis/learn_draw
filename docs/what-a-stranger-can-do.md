# What a stranger can do here

This page answers one question: **if you have never seen this project, what can you actually try,
and what should you not expect from it yet?** No setup is needed to look; a small guided exercise
is about ten minutes. Everything below is written for a first-time visitor, not for the people
who built the tools.

## 1. See what the project can do

Open the [R4 gallery](evidence/2026-11-30-r4-gallery/README.md): three finished drawings — a
person watering a plant, reading glasses resting on an open notebook, an empty bucket hanging from
a wall peg — each shown next to the drawing it was checked against, plus the first drafts and
failed drafts kept honest. The gallery's own limit table tells you what each drawing proves and
what it does not.

## 2. Try one small example yourself

From the repo root, set up the project's own Python environment first (requires
[uv](https://docs.astral.sh/uv/); `VIRTUAL_ENV=.venv` keeps the dependencies inside the project
environment even when your shell already has another Python active):

```sh
uv venv .venv && VIRTUAL_ENV=.venv uv pip install -e .
```

Then the shortest path is a two-render angle edit on a desk sign:

```sh
mkdir -p .tmp
work=$(mktemp -d .tmp/assemble.XXXXXX)
cp docs/evidence/2026-11-30-author-loop/desk-sign.yaml "$work/study.yaml"
scripts/draw assemble "$work/study.yaml" -o "$work/before.svg"

# open before.svg in a browser, then edit `sign.tip` in study.yaml from 62 to 48
scripts/draw assemble "$work/study.yaml" -o "$work/after.svg"
```

**Expected result:** `after.svg` shows the sign lowered around its fixed bottom edge — one angle
changed, the panel and its two marks move together. That is the whole first loop: one file edited,
one command re-run, two pictures compared.

If you want to go further, the [rigid-part guide](evidence/2026-11-30-author-loop/GUIDE.md),
section **“试一遍 / Try it”**, adds an optional byte-reproducibility step: the same input rendered
twice yields byte-identical SVG, checked with `cmp`. It is a deeper check, not a requirement of
the first experience. If you would rather do a four-step practice in Chinese, the
[transfer exercise](evidence/2026-11-30-transfer/TRY.md) walks you through adapting a part to a
new pose. `scripts/check-env` tells you whether the Python side is ready (exit **2**: no
interpreter, **3**: missing dependencies, **0**: imports work — a 0 does not mean any rendering
backend is installed).

## 3. What the limits are, in plain words

### What this project can answer today

- **One fixed evidence package has been rebuilt exactly, on a verified scope.** Its SVG was
  independently rebuilt from its frozen inputs with zero byte difference. Its PNG was rebuilt
  pixel-identical (288,000 pixels, zero difference) — but only on one specific environment,
  WSL x86_64 with Chrome 158. This is a demonstrated scope, not a universal claim about every
  drawing or every machine.
- **A guided edit–check–verify loop runs on a clean checkout**, with the commands above.
- **Three drawings carry independent read-back:** two readers who had not seen the titles or
  sources could each identify the three supported shapes. The gallery says where each reading is
  thin.

### What evidence is still missing

- **PNG output on your machine is not verified.** The pixel-identical PNG rebuild was demonstrated
  on exactly one environment (WSL x86_64, Chrome 158). Everywhere else — including any native
  Windows or macOS setup — treat PNG output as unverified until you run it yourself.
- **Some joints genuinely do not read, and that is a property of the drawing method, not of your
  eyes.** In the bucket drawing, flat-shaded orthographic projection renders the through-rod as
  four fragments with gaps of 82 px and 91 px, so the peg-and-handle connection reads as four
  unrelated stubs. A variant with a cotter pin did not read the pin either. These are negative
  results of the current drawing method; no amount of looking harder fixes them.
- **The geometry checks that exist are local, not global.** They catch specific designed errors;
  passing them is not proof a drawing is correct, and there is no global acceptance threshold.
- **The gallery is three drawings.** It does not establish a general drawing capability, and a
  larger fourth drawing has been deliberately deferred until the unread joints above are solved.

## Where to go next

- [Gallery](evidence/2026-11-30-r4-gallery/README.md) — the three drawings and their honest limit table.
- [Try it](evidence/2026-11-30-author-loop/GUIDE.md) — the ten-minute edit–check–verify loop.
- [Transfer exercise](evidence/2026-11-30-transfer/TRY.md) — a four-step Chinese-language practice.
