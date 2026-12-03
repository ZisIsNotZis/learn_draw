# 3283 — "Threading the needle": an original seated picture, and the gate that can tell it from a wrong one

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

One drawing, made by code: a seated seamstress at a hand-crank sewing machine, a needle held upright in
her near hand, the thread's end pinched in her far hand a hand's width from its eye. **The picture is the
deliverable.** The evidence exists so a reader can check the picture without trusting me.

![the delivered picture](evidence/A-seated-work/artwork.png)

## Check it — one read-only command

```
.venv/bin/python .scratch/3283-seated/verify.py
```

Read-only: it writes nothing outside a temporary directory **and says so in the exit code**. Eight
claims, and it exits 0 only if all hold. Files that were already in the slice when it started —
a `__pycache__` from an older checkout, for instance — are reported as inherited, not failed:

| # | claim | how it is checked |
|---|---|---|
| 1 | **Present** | three artifacts in both packages, non-empty; a hole fails, never skips |
| 2 | **Reproducible** | each package rebuilt into a temp dir must match the shipped SVG byte for byte |
| 3 | **Depth-derived** | path count equals the report's; no `stroke`, `clip-path`, `opacity`, `<g ` or `style=`; nothing is decided by paint order |
| 4 | **Contacts** | near sole on the floor, far sole on the pedal, hip on the seat, lap's front edge at the knee — re-derived from `seated/world.py`, compared with the report |
| 5 | **The comparison is bound to the shipped bytes** | `evidence/comparison.json` is **recomputed** from the two shipped PNGs and SVGs and must equal what is stored; every record carries both digests |
| 6 | **The comparison means what the picture says** | candidate has a lap plane whose top edge is horizontal within 5°, its front corner within 2 cm of the knee joint and its underside within 2 cm of the slab's floor; the control has **no** lap plane; the seat comes out the same in both |
| 7 | **The shipped PNG is its own SVG rendered** | byte-identical re-render through librsvg, for both packages; a hand-patched PNG cannot satisfy it |
| 8 | **This run wrote nothing** | the slice's file tree is snapshotted before the first local import and compared after, by content; any file this run adds, removes or changes fails, including a `__pycache__` it created. A cache that was already there is listed as `caches_inherited` and does not fail |

Current: `candidate 0f34abba6ce1  control 5553554ed705  reproducible: both` → `RESULT: PASS`.

Claim 8 is checked last, against a snapshot taken first. The first version of this file promised a
read-only run and never checked it; the supervisor's clean-archive run
(`/var/tmp/learn-draw-f2ea00a.gG15ot`) found `__pycache__` in `seated/`, `vendor/` and the slice root,
because importing the slice's own modules caches bytecode. Fixed at all three entry points with
`sys.dont_write_bytecode`, and the promise is now a check.

The first fix of that check over-corrected: it failed on *any* `__pycache__`, so an old checkout that
still carried the previous version's cache — with the artwork correct and nothing changed by the run —
exited 1 blaming itself (person's receipt `/var/tmp/learn-draw-d386cc4.Xo0eSM/existing.verify.stdout`).
The claim is "**this run** wrote nothing", so the snapshot is taken before the first local import (a
cache written while importing is still this run's) and files present at entry are reported as
inherited instead of failed. `RECEIPT.md` round 4 has both directions.

## The defect this slice shipped and then fixed

The first version of this gate **trusted** `comparison.json`. Replace the delivered PNG with the
control's and the gate still said PASS while the two pictures were identical. Supervisor's receipt:
`/var/tmp/learn-draw-evidence-binding.NFZ222/receipt.json`. Three separate holes, all fixed here:

1. **The comparison was not bound to the image.** It now carries both files' SHA-256 and is recomputed
   by the gate from the shipped bytes — a swapped PNG changes `lap_px` from 9349 to 105 and fails.
2. **A black PNG still produced a measurement**, because the mask came from the SVG alone. A part is now
   visible only where the SVG puts it **and** the PNG paints it in that part's own fills.
3. **Colour counting over-reported the lap**, because a fill is shared (`#223134` is the apron's dark and
   also the bib, the hip and both thighs). The lap's region is now the SVG's own `lap-*` paths, so the
   measurement is of the lap and not of the garment.

`evidence/TAMPER-TEST.md` holds four verbatim runs from an isolated copy with the gate's own exit codes:
clean 0, control-PNG swap 1, black PNG 1, control-SVG swap 1.

The same class of error was in the text: an earlier draft of this README quoted **"knee: 2 cm"** as a
finding when that number was echoed from the source and would print on a black frame. There is no
standalone "knee 2 cm" claim now — the knee is checked as an *image* measurement
(`lap_front_x_cm`) and fails with "the lap's front edge could not be located in the PNG" when it is not
there.

## What is in the two packages

```
evidence/A-seated-work/   artwork.svg  artwork.png  build-report.json    ← the delivered picture
evidence/control-w4off/   …same three…                                    ← the comparison's control
evidence/comparison.json  the measurements, both frames, with both digests
evidence/comparison.png   the two frames stacked
evidence/TAMPER-TEST.md   four gate runs on tampered copies
vendor/                   the two baseline modules this slice imports, with PROVENANCE.md
```

SVG `0f34abba…`, PNG `5d0ae18e…`, 83 pieces, 2047 faces, 137 visible depth-resolved paths, 900×800.
Rebuild:

```
.venv/bin/python .scratch/3283-seated/build.py --out DIR [--variant full|w4off]
.venv/bin/python .scratch/3283-seated/compare.py     # rewrites evidence/comparison.json
```

The PNG is that SVG through **librsvg 2.63.3 via cairo**. There is no browser on this host; the supervisor
has now looked at it in Chromium as well, and reported the same reading.

## The one comparison, and what it says

Both builds come from the same assembly; the control switches off two of W4's rules from
`.scratch/3282-lap-form/RESULT-R4.md`: the apron's lap is a horizontal slab whose front edge is the knee,
and the cloth stops there instead of falling as a curtain.

| measured from the shipped files | candidate | control |
|---|---|---|
| lap plane present in its own SVG | **yes**, 5 paths | **no**, 0 paths |
| lap plane's visible area | **9349 px** | 0 px |
| lap's top edge (slope) | **+0.9°** from horizontal | — (no plane) |
| lap's front corner | x = −33.3 cm (knee joint: −33.0) | — |
| lap's underside | y = 50.2 cm (slab's floor: 50.2) | — |
| curtain (the control's alternative) | 0 px | **7157 px** |
| seat board visible | 1509 px | 1509 px |

Read the last row as the control's own check: the two builds differ in the lap **and nowhere this
measures**. The supervisor read the two frames side by side and described the same thing — *"the
difference is mainly whether the apron covers the knee and the thigh's plane; the seat board shows only
from behind the hip in both."* That is a correction to an earlier claim of mine, which said the board
showed on both sides of her: at this camera it shows behind the hip, and the numbers agree (seat columns
5.9–20.0 cm, all behind the hip joint at 0.0).

## The picture, and why it looks like this

Subject, dress and composition are this drawing's own. The method is the project's: every form is a
closed silhouette in a profile drawing plane, its light cells are clipped from its own outline, and each
piece declares one depth. `scripts/vector_visibility.visible_regions` decides what covers what, so no
piece knows what it hides. The ink line is geometry too — each piece is backed by a slightly larger copy
of itself in the line colour, one depth behind it.

What took the time, and what the failures taught:

- **A tube around a limb is a volume, and at 900 px a volume reads as low-poly plastic.** Builds r0–r5 are
  that failure, kept in `history/`. A cel — one silhouette, two or three cells, a declared depth — reads
  as a drawing.
- **The seated structure is four relations**: the buttock plane on the seat's plane; the lap a slab whose
  front edge is the knee; the seat board visible behind the hip; the far foot on the pedal and the near
  foot on the floor.
- **Two masses of one garment on the same value merge into one shape.** The apron's three values are
  counted: hip (darkest), lap top (lightest), lap front (between). Three attempts at a coloured hem
  failed — a saturated patch on cloth is a pocket — and the hem that works is a navy band on the knee's
  vertical face.
- **What she is doing is three objects plus a gaze.** Hands flat on the bed read as *resting* (the
  supervisor's first note on the previous frame said exactly that). A needle upright, a thread end
  pinched in the other hand, the spool it comes from, and a gaze tilted down at them is a *threading*.
- **Depth numbers are physical, not paint order.** The thread must be nearer than the sleeve that crosses
  it; at 12.0 against the arm's 10.0 it was in front, but the sleeve's own drawing put it behind and cut
  the thread in two.

## What this drawing does not solve

1. **The machine is simplified to read** — column, bed, arm, head, handwheel, presser foot, pedal. No
   bobbin case, tensioner or treadle. It says *sewing machine*; it would not satisfy a mechanic.
2. **The far arm's elbow is hidden behind the near forearm** at this camera. The solver reaches the pose
   with slack, but the joint is not visible.
3. **The hands are two-fingered pads with a thumb.** At 5.4 px/cm, four fingers were five lines of noise.
   And they are doing something other than what `PROTOCOL.md` first predicted: not "one hand at the
   cloth under the presser foot, one turning the wheel", but both hands threading a hand-held needle.
   The old wish is kept in `PROTOCOL.md` as history, with a term-by-term table of what each became.
4. **Nothing casts a per-part contact shadow.** The stool has one cast shadow under it, not three
   shadows under three feet; the machine has one, the pedal one. Every support does meet the floor —
   that is a named constant the gate checks — but the shadow is not per-contact-point, and the
   protocol's term 4 is therefore **partly** met, as its table now says.
5. **The knee is one knee.** The lap's front corner is the near knee; the far knee is behind the lap and
   the far shin only appears below it.
6. **The thin thread is the most renderer-dependent thing in the frame** (0.11 cm half-width ≈ 0.6 px). It
   was judged on librsvg; the supervisor's Chromium view is the higher evidence if the two disagree.
7. **The threading pose has one outside read** (the supervisor's second note, which also confirmed the
   sitting and both feet). Both notes were made against earlier states than the shipped bytes; the exact
   frames are recorded in `history/`, and the acceptance line in `PROTOCOL.md` is what a fresh read
   should be made against.
8. **Roadmap:** R1a parked, R1b has no sealed held-out brief, R2–R4 untouched. This slice closes no
   roadmap item. W3/W4 remain the local method evidence they were.
