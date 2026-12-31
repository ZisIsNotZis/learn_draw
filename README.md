**[Independent illustration gallery, source and replay](illustration/README.md)**

**English** | [简体中文](README.zh-CN.md)

<img src="assets/logo.svg" alt="learn_draw" width="200" height="40">

# learn_draw

**Project status: not complete — the project is unfinished and not accepted.** See [project status](docs/project-status.md) for what a reader can verify today and what remains evidence-bounded.

**[Open a drawing and run the examples](docs/what-a-stranger-can-do.md)**: setup and verified limits.

**[Small 3D studies](docs/evidence/2026-11-30-author-loop/GUIDE.md)** · Assemble named parts from YAML, revise a pose, and rebuild an earlier version.

**[R4 exhibition: Three Ways to Support an Object](docs/evidence/2026-11-30-r4-gallery/README.md)** · See three finished drawings, the comparison images and the offline review.

**Try it:** [Study one image, draw a new subject, and revise from one critique](docs/evidence/2026-11-30-transfer/TRY.md) (Chinese).

**One joint, made readable:** [a pin through two lugs](docs/evidence/2026-11-30-joint/README.md) keeps the camera and the drawing and changes only the crate-top joint, then records what a reader who saw nothing else could say about it. Both SVGs rebuild byte for byte from a clean clone: the `assemble` compiler has been tracked since `26b8d784`.

> **In development.** Original drawings and reader notes are available below. In [Before the Last Bus](.scratch/3567-transfer/RESULT.md), a first-time contributor used the shared CPU tools and a short brief to draw an original scene. Two cold readers saw the same fox partly hidden by the station post. The local [fox-and-glass edit](.scratch/3586-edit/README.md) shows preview, save, and restore without changing drawing code. The [pond study](.scratch/3546-pond/README.md) keeps its paired depth control and has a [lily-pad edit](.scratch/3609-pond-edit/README.md). Both editors share the [version checks and recovery rules](.scratch/3628-edit-versions/README.md).

**Before the Last Bus — [compare the published original and the fox-passing revision, then recover either version](.scratch/3688-late-stop/README.md).** The revision is a separate take; it does not replace the published painting.

**At the Waterline — [see how a new painting changed after a cold read, and recover either version](.scratch/3708-shore/README.md).**

**Under the Eaves — [see what two cold readers found in a rainy courtyard with a sleeping cat](.scratch/3750-eaves/README.md).** This fixed-view study uses SVG clipping rather than a 3D visibility pass.

*Learning to draw as a computed skill — every picture built from declared parts, relations and depth, and judged one term at a time.*

**No diffusion, no pixel generation, no traced endpoint: the drawing itself is the deliverable, so each image is assembled from named components whose geometry is computed, whose visible cuts are decided by 3D depth, and whose quality is read against a written six-axis rubric by independent sighted reviewers before the person whose judgement it awaits ever looks at it.**

![The reference (left) and the project's own render of it (right), 1024×1024 each](.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/check/side-by-side.png)

*An earlier articulated-figure study: the reference `image.jpg` (left) beside `A-full-figure-v2` (right) — 62 parts in 32 objects, every landmark a relation, every visible cut computed by the depth engine, the reference closed after it seeded the layout. Side-by-side produced by `scripts/draw check`. The picture is whole and unfinished: its own independent review pair scores it A3 / B4 / C3 / D1–3 / E4–5 / F3–4, so it is not yet at the milestone bar, and its remaining defects are the person's reading to rank.*

## See it, then check it — two original plates, no browser needed

[!["Unloading" — a standing worker lowers a crate from the pier to a second worker at a hand-cart below](.scratch/3279-original/out/plate1.png)](.scratch/3279-original/out/plate1.png)
[!["The ledge" — one seated figure writing in an open ledger on a side ledge](.scratch/3279-original/out/plate2.png)](.scratch/3279-original/out/plate2.png)

*[`out/plate1.png`](.scratch/3279-original/out/plate1.png) · [`out/plate2.png`](.scratch/3279-original/out/plate2.png) — one builder, two subjects: a
standing pair unloading a crate, and a seated figure keeping a record. Both are original, drawn by
code from declared parts, with every visible edge decided by the depth engine.*

The seated study this round keeps — the skirt-and-bearing reading, with what was tried and
rejected — is [`.scratch/3966-figure/`](.scratch/3966-figure/README.md): one picture with the trial
beside it, and a four-step rebuild that needs no reference image, no browser and no network.

The next seated construction study adds a hand against the stone, both shoes, and an offline rebuild. A separate stage-floor kit replays strict CLI checks against the historical waist drawing. [Drawing study and stage-floor kit](docs/evidence/2026-11-30-drawing-study/README.md)

The whole slice — both frames, the SVG each was rendered from, the shared builder, the readings and
the full record — is [`.scratch/3279-original/`](.scratch/3279-original/README.md) (["#3279"](.scratch/3279-original/CANDIDATE.md)
is only its exercise number; it is not needed to use it). To confirm that what you just looked at is
what the source builds, one read-only command:

```sh
cd .scratch/3279-original
python3 verify.py                                   # numpy, librsvg-2, cairo, gobject-2.0 — no Chrome
PYTHON=/path/to/python python3 verify.py            # name one that has them, if python3 does not
```

`python3`, not `python`: a stock Debian/Ubuntu install ships no `python` command, so the shorter
line fails with `command not found` before the gate ever runs. If your `python3` lacks the four
libraries, the Quick start below makes a `.venv` that has them; then
`PYTHON=../../.venv/bin/python python3 verify.py` from this directory, or just come back to this block
after it.

It exits non-zero if any of the four artifacts is missing, if a rebuild is unstable, if the rebuild
differs from the shipped bytes, or if a plate authors paint order; a deleted artifact is named
`MISSING` and stays deleted. Acceptance and rebuild are separate commands on purpose — that split is
explained in that directory's README, which should be read before `./build.sh` (mode `100755`; use
`bash build.sh` if a checkout lost it).

**One independent reuse:** [《渐深》 ("Deepening")](teaching/r1-reference-free-method/deepening/README.md) — one ray, two poses, read as such by two independent AI first readers. The page has the finished image, which published depth calls it borrowed, what the work wrote itself, and the commands that rebuild both SVG and PNG from a pinned checkout.

## Quick start

```bash
git clone --recurse-submodules https://github.com/ZisIsNotZis/learn_draw
cd learn_draw
uv venv .venv && VIRTUAL_ENV=.venv uv pip install -e .      # numpy, opencv-python-headless, pillow, pyyaml
scripts/draw --help                       # the toolchain
```

Most of the toolchain — metrics, diffs, the ratchet, and checking a drawing from a PNG — needs no
browser. Painting an SVG to PNG through `scripts/renderer.py` does: it takes the newest
`chromium_headless_shell-*` from the Playwright cache, or whatever `CHROME_HEADLESS_SHELL` points at.
The SVG `check` below and the `test_scene.py` smoke suite further down ask for it, because they paint
through it; the PNG-in commands do not, and neither does the plate builder in `.scratch/3279-original/`,
which rasterizes through librsvg rather than Chromium.

Rebuild the figure in the screenshot and its whole check bundle (a few minutes: the depth engine is
pairwise over 4,961 faces):

```bash
PKG=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
OUT=.tmp/rebuild                # outside $PKG, so the shipped bytes stay verifiable
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python $PKG/source/build_full.py --out $OUT/artwork.svg --report $OUT/build-report.json
.venv/bin/python $PKG/source/manifest_full.py --check         # the shipped bytes, still 26/26
scripts/draw check $OUT/artwork.svg --outdir $PWD/$OUT/check  # needs a browser: it paints to PNG
```

Write **outside** `$PKG`. `manifest_full.py --check` compares the package's exact expected file list,
so overwriting `$PKG/artwork.svg` turns `26/26 entries OK` into `MANIFEST MISMATCH` and the only
artifact the package can vouch for is gone until you `git checkout` it. Rebuilding to `OUT` leaves the
shipped sample, its build report and the manifest intact. (`PYTHONDONTWRITEBYTECODE=1` is there for a
literal reason: importing the package's source would otherwise drop `__pycache__/` inside `$PKG`.
Those are gitignored and skipped by the manifest, so nothing breaks — but "outside" should mean
outside.) Writing the bundle to `$PKG/check` does not
trip the manifest, which skips `check/`, but it does overwrite the files a reviewer is handed: it
replaces `draft-fullres.png`, `draft.png` and `report.txt` with the rebuild's own and, because a
reference-free bundle writes no side-by-side, leaves the shipped `side-by-side.png` sitting beside
stale images it no longer matches — hence `$OUT/check` here.

What you get: the rebuild is `da4925dc…`, deterministic and not the shipped `82e5d2d4…`. The two are
not byte-identical, not triangle-for-triangle identical, and not pixel-identical either: 19 of the 61
filled parts are cut into a different number of triangles (32,058 vs 32,065 for the whole figure), so the
same source state would not reproduce the shipped file byte for byte. What is unchanged is the drawing as
a picture — the same 62 declared parts, of which 61 produce a visible fill region (`A-left-cuff` produces
none in this frame), drawn as 64 fill elements over those 61 ids in the same order with the same fill
attributes, the same 134 stroke paths byte for byte, every part's own filled area to within
6·10⁻⁴ px² of ~656,000 px² in total, and a silhouette that is identical at 1024×1024: 0 px of difference
(872,368 px that are not the background colour in each render). Rendered at 1024×1024 by the system
librsvg (2.63.3, through cairo), 40 of 1,048,576 pixels differ, by at most 3 of 255 per channel: 35 of the
40 sit next to a differently coloured pixel in the shipped frame, 2 meet one only at a corner, and the
last 3 are single 1/255 steps whose whole 3×3 neighbourhood is one flat colour — all three inside
`fill-A-bow-ribbon`, a part that was re-cut (976 triangles against 985). A second, different instrument
gives a larger number that is easy to misread as a picture difference: painting the parts flat and
un-antialiased (PIL polygon fill, painter's order, 1024×1024), 231 of 1,048,576 samples change which
element owns them — 198 of them hand the sample to a different part, the other 33 to a different element
of the same part, and the largest single move is 68 samples that `fill-A-fold-mint` owns in the shipped
frame and `fill-A-fold-cream` owns in the rebuild, with none moving the other way. Those 231 are sample
owners at element boundaries, not pixels of the picture: 39 of the 40 rendered pixels are not among them,
and the two counts do not add.
The honest wording is "same drawing, different tessellation, different bytes", not "same drawing, different bytes".
Which epsilon or input ordering moved between the state that produced `82e5d2d4…` and the source in
this package is not identified here, and no committed change to the source has ever moved the bytes.
The shipped check bundle is `$PKG/check/`; `$OUT/check/` is the rebuild's own.

## What it can do now

- **One command per judgement pass.** `scripts/draw check <art> --ref image.jpg` writes the whole
  bundle a reviewer needs: the 1:1 draft, a side-by-side, magnified REF|DRAFT crops of the worst
  regions with their coordinates, and `report.txt` with the metrics — no verdict, by design.
- **Metrics as an alarm, never a target.** Edge-F1, colour distance, coverage and edge-only diffs
  (`cyan` = missed line, `magenta` = invented line) are logged per iteration; a ratchet floor in
  `.scratch/00-tooling/baseline/` makes a regression visible instead of calling it progress.
- **Relations instead of coordinates.** `scripts/relate.py` resolves a YAML spec whose every position
  is expressed against the frame or another shape into absolute geometry, and materialises `region`
  nodes into frozen `traced` sidecars.
- **Depth decides what shows.** Components are 2D artwork plus a 3D support surface; the triangle
  depth engine clips the visible fragments. Nothing in a scene declares `visible_ranges` or paint
  order — that the hat is behind the hair and the falls in front of the sleeves is a depth result.
- **Generated ribbons.** One continuous two-sided strip on a computed support, with transverse camber,
  a bounded return bend, and per-material-side stripes — mesh, projection and visible fragments are
  all compiler output.
- **Articulated construction with a visibility oracle.** `scripts/articulated_construction.py` plus
  `scripts/vector_visibility.py` build a posed figure from joint/taper parameters and check the
  painted result against an exact reference visibility solver.
- **A whole figure, reference-free at build time.** `A-full-figure-v2` composes 62 parts in 32
  objects into the reference's own 1024×1024 frame, reads no image, and binds its bytes with a manifest
  whose `--check` re-verifies them.

- **A cel drawing, with a comparison a reader can re-measure.** `.scratch/3283-seated/` is one
  original seated picture built from a solved skeleton in a profile drawing plane, plus a control with
  two rules switched off. Its gate recomputes the comparison from the shipped SVG and PNG, and
  requires the shipped PNG to be exactly the shipped SVG rendered, so a swapped or locally patched
  image fails it: `.venv/bin/python .scratch/3283-seated/verify.py`.
- **A picture read cold by independent reader agents.** `.scratch/3284-door/` is one 470×760 cel
  drawing whose reads were made by separate AI agents, each started with one PNG path and a question
  list and told to open no other file; the two reads of the shipped frame are kept beside it, with the
  parts they disagree about, and a rejected follow-up build is retained because its two reads are the
  evidence against it. No human has read these frames yet, and the question list names the scene's
  elements (a carried object, a door, rain, who gives way), so what is tested is whether the picture
  answers those questions, not what a stranger would volunteer. One command rebuilds both frames and
  compares the bytes: `.venv/bin/python .scratch/3284-door/verify.py`.
- **A heavy load on an outside stair.** [Sixteen revisions of the 640×700 drawing](.scratch/3369-haul/README.md)
  keep the frames and their build reports. Two independent readers of r14 and r15 saw the shoulders
  carrying the weight and the hands steadying the load. Two rail posts are still close enough to
  the load to obscure that reading. `.venv/bin/python .scratch/3369-haul/verify.py` rebuilds r15 from
  source and checks the earlier frames against their individual reports.

## Architecture

Three layers, one direction: authoring produces geometry, geometry produces an image, and the image is
judged by a harness that never edits it.

1. **Authoring — relations.** A spec names shapes and states where they sit in relation to the frame or
   to each other; `scripts/relate.py` resolves it. Vocabulary — ellipse, rotated dome, catmull route,
   tapered strip, polar clover, ribbon, eye — is finite, so a shape larger than a handful of landmarks
   has to come from a generator.
2. **Depth — components and supports.** A component is local 2D artwork (u, v) mapped onto a support
   surface in 3D; a camera projects it; overlapping triangles are depth-tested. The author declares
   attachment and coarse spatial relations, the engine derives every occlusion. `scripts/scene_render.py`
   compiles the resulting scene to SVG and through Chrome to PNG.
3. **Judgement — the check bundle and the ratchet.** The render is measured, diffed, cropped and logged;
   a fresh-context reviewer sees the images and nothing else. A picture that its own review rejects is
   never put in front of the person whose judgement it awaits.

```
docs/          the chain, one home per meaning: 0 roadmap · 1 problem · 2 goal · 3 requirement
               (P1–P41) · 4 usecase · 5 product · 6 architecture · 7 interface · 8 detail · 9 implementation
scripts/       the toolchain: draw.py (CLI) · relate.py · scene_render.py · renderer.py ·
               ribbon_family / ribbon_surface / ribbon_return / ribbon_drawing ·
               articulated_construction · vector_visibility · figure_scaffold ·
               spatial_sketch · similarity.py · tests/
.scratch/      the record area: NN-slug/ exercises with spec, work, evidence and log; the ratchet floor
inbox/ mail/   messages: what an upward report says, and this project's own mailbox
teaching/      reference-free method notes and the public role card
vendor/        third-party learning material, submodules, never edited
assets/        the logo
image.jpg,     the reference target and the component plates cropped from it (study material,
*.png          not covered by the code licence — see Licensing)
```

`AGENTS.md` is the entry point for an agent working here: the rules that override habit, and a table
that routes any question to the one document that owns it.

## How to develop

The environment is `pyproject.toml`'s: `uv venv .venv && VIRTUAL_ENV=.venv uv pip install -e .`, Python ≥ 3.11. Scripts are
run through the `scripts/draw` wrapper, which prefers `.venv/bin/python`.

The three gates before a commit that touches code or a drawing (from `docs/9_IMPLEMENTATION.md`):

```bash
.venv/bin/python scripts/tests/test_scene.py                                    # smoke suite
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg        # all deltas +0.000
# render the same spec twice and compare sha256                                   # determinism
```

The other suites in `scripts/tests/` are `unittest` modules and run on their own, e.g.
`.venv/bin/python scripts/tests/test_ribbon_family.py`; a drawing package carries its own suite next to
its build (`.scratch/…/tests/`), run with `.venv/bin/python -m unittest discover`. `pyrightconfig.json` configures
Pyright for editors that read it.

## Contributing

This is a personal study with a strictly written method; read [`CONTRIBUTING.md`](CONTRIBUTING.md)
before opening anything. The short version: a change is justified by a statement about the drawing, not
by a metric moving.

## Roadmap

**Implemented**

- The measurement harness and the ratchet (`check`, `diff`, `compare`, `ref palette`, `measure`, `log`,
  `baseline`, `freeze`) and the headless renderer that every tool shares.
- The relational authoring layer and the scene compiler.
- The 2D exercise ladder — bust, torso, cloth, ribbon, fields, assembly — through the reference-closed
  and reference-free withdrawals, with their evidence under `.scratch/`.
- The ribbon engines: continuous strip on a computed support, camber, return bend, depth-visible ink.
- Articulated construction with an exact vector visibility oracle.
- `A-full-figure-v2`: the whole figure, reference closed, building deterministically from 62 declared
  parts in 32 objects, 61 of them visible in the built frame (the left cuff is built and fully
  occluded); its independent review pair scores A3 / B4 / C3 / D1–3 / E4–5 / F3–4, and the picture
  is with the person whose judgement it awaits.

**Planned**

- The person's reading of the full figure — which defect matters is his call; then that defect's
  repair, with the review pair's named five (the seated lap, the face, the bow, the hair, the left
  field's wave) on the table.
- The two object studies (a bow, a reference-free hand holding a dish), built, twice failed on their
  images, and now parked at the person's direction rather than deleted.
- Integrated acceptance of the articulated study: reference-absent reproduction, and the sealed held-out
  brief read only when its release is authorised.
- Responsive components and pose variation; then a composed, reference-based illustration; then a
  bounded body of transfer work, ending in an original drawn from a short intent brief alone.

The direction is unchanged and it is not a benchmark: the skill is the deliverable, so each stage closes
its own reference — reproduce a given picture, then reproduce it with the reference gone, then draw a
new one from intent, up to a Starry-Night-class scene that no parameter was fitted to.

## Where the facts live

`docs/` is the project's memory and answers by question, not by date: `0_ROADMAP.md` (milestones, gates,
the current advance), `1_PROBLEM.md` (why), `2_GOAL.md` (what good means), `3_REQUIREMENT.md` (the
binding rules `P1`–`P41`), `4_USECASE.md` (the loop and the review protocol), `5_PRODUCT.md` (the
authoring language and the adopted canons), `6_ARCHITECTURE.md`, `7_INTERFACE.md`, `8_DETAIL.md`,
`9_IMPLEMENTATION.md` (commands, gates, environment). `.scratch/`, `inbox/`, `mail/` and `teaching/`
hold records: what was run, what came back, on which revision — they keep their dates and their dead
links, and they are never a second home for a fact.

## Licensing

The **code and documentation** in this repository are free software under the **GNU Affero General
Public License v3.0** — see [`LICENSE`](LICENSE).

**Third-party material is not covered by that grant.** This repository also contains reference and
target imagery used as study material:

- `image.jpg` — the drawing target (a third-party illustration);
- `head.png`, `head_hat.png`, `hat.png`, `ribbon.png`, `cloth.png`, `dress.png`, `cutout.png` —
  component plates cropped or redrawn from it;
- renders and comparisons under `.scratch/**/evidence/` that reproduce it.

Those files remain the property of their original rights holders and are included only as the
reference a study of this kind requires. The AGPL grant above applies to the project's own code, docs
and outputs, not to them. `vendor/` holds third-party learning material under its own licences.
