# FRICTION — an outsider's account of making one picture here

I had never made a picture in this repository. Read order was `README.md` → `docs/9_IMPLEMENTATION.md` →
`CONTRIBUTING.md` → `scripts/draw --help` → `.scratch/3283-seated/{README,PROTOCOL,build.py,seated/*,vendor/*}`.
Elapsed: ~95 min against a 70-minute box, of which ~25 min was lost to fights described below.

## Where the method carried me (a nameable thing decided it)

1. **`scripts/vector_visibility.visible_regions` did all occlusion.** My two figures had ~40 pieces each
   with depths typed by hand. Two arms crossing two bodies and a chair, and I never once computed an
   intersection. Round 3 already had the chair's rail correctly cut by B's near hand and the far hand
   behind it. This is what makes the method worth using rather than re-teaching myself to draw: the
   *only* thing I had to get right per piece was one scalar.
2. **`Cel.piece(..., ink=...)`'s "backing in line colour at depth − 0.9".** From
   `3283-seated/seated/cutout.py:106`. I would have drawn outlines as strokes; strokes are geometry
   here only if you offset them, and the "behind by a hair" trick makes a contour that the depth engine
   can cut. That is why B's hood has a rim against the bright opening and no stroke anywhere.
3. **`seated/world.py`'s `paper()` + one `SCALE`.** I copied the *shape* of the file (a `paper()` and one
   depth dict), not one number. Having all coordinates in centimetres and one paper mapping is what let
   me reframe the whole picture (build E, paper 1000×750 → 470×760) by editing 3 lines instead of 400.
   Reversing the vertical (`ORIGIN[1] - y*SCALE`) also means the sign errors I normally make in screen
   coordinates simply could not happen.
4. **`figure.elbow(root, hand, pole, upper, fore)` raising `cannot reach`**. `3283-seated/seated/figure.py:59`.
   It refused twice: B's arms couldn't reach a chair at y=74 (span 66.1 vs 58) and A's hanging hand was
   58 cm from a 53 cm arm. Both were real modelling errors — the chair was at knee height, so "carrying
   it in both hands" would have been a lie. A solver that raises rather than stretching the limb is worth
   more than one that draws something.
5. **`limb.raster(svg, png, w, h)`** — cairo/librsvg through ctypes, no browser. It worked first try and
   is byte-deterministic. This is the single most valuable file in the repo for anyone on a headless host.

## Where the method did not carry me (what I invented, and what it cost)

1. **"One depth per piece" is a lie for a doorway.** The wall with a hole in it cannot be one piece at one
   depth: the reveal (6 cm deep) has to be a separate plane, the threshold another, the leaf another, and
   the wall itself must be *split around the opening* in the drawing plane. `3283`'s world has no
   architecture except a flat wall + baseboard, and `9_IMPLEMENTATION.md` does not mention the problem.
   I burned builds A–D and two wall patches on this: the first frame had a grey slab behind figure A
   that was my "wall-catch" reading as a second pier. Cost: ~25 min.
   **What the method needs and lacks:** a way to express a solid with a hole, or a sentence saying
   "split it in plan, one depth per face". `3283`'s own answer — draw the far thing first and let the
   near thing cover it — is only in the code, never in the prose.
2. **No value/contrast guidance beyond `3283-seated/seated/palette.py`'s docstring.** I had the right
   idea (bright outside, dim room) but got three passes wrong: A's collar as a near-white ball under the
   jaw, a pale bib reading as a scarf, the far arm reading as a wing behind the coat. `3283`'s palette has
   a comment saying "three readable value levels" and that is the entire instruction. What would have
   saved two builds: a note that a *light mass against a dark field* cannot also carry a light collar, and
   that any second mass at the same value as the coat will merge with it.
3. **Hands.** `3283` explicitly says its hands are "two-fingered pads with a thumb, not four-finger hands"
   (README limits). Nothing tells a newcomer what size reads as a hand at a given px/cm. At 3.6 px/cm my
   9 cm open hand is 32 px and the fingers are 2 px bands; they read as a tiny ladder. The honest fix is
   a larger scale or a coarser hand, and I only learned that by looking.
4. **Nothing tells you the frame size before you draw.** `3283` picks 900×800 *from* its subject (its
   `world.py` says so) — but as a newcomer I picked 1000×750 first, drew into it, and found the figures
   occupying half the width. The lesson ("the frame is set by the subject") is one sentence in a comment
   in someone else's file; it should be in the method's docs, because it cost me a re-frame.
5. **`scripts/draw check` was useless to me.** It wants Chrome. My whole workflow was
   build → open PNG → look. That is fine, but the docs present `check` as *the* judgement loop
   (`9_IMPLEMENTATION.md` "The drawing loop"), and on this host there is no judgement loop at all: no
   side-by-side, no edge-F1, no crops. `3283` invented its own `verify.py` and `compare.py` for exactly
   this reason; a newcomer has no way to know that from the docs.
6. **No guidance on layering two figures in *depth* vs in *paper*.** My A and B are separated across the
   page, so the depth engine never had to resolve them against each other — meaning my most interesting
   depth decisions (does A's giving hand pass in front of the door leaf?) were never exercised. I chose
   the easy composition because I could not tell from the docs how much depth separation two people need
   before they stop reading as one mass. `3283`'s `world.py` comment about the far leg ("less than about
   8 cm of separation and the far shin disappears") is the only number of this kind anywhere, and it is
   about one figure's own limbs.

## Concrete omissions I would fix first

| what | where it should be | why it hurt |
|---|---|---|
| a doorway/wall-with-a-hole means *split in plan* | a note in `9_IMPLEMENTATION.md` under the drawing loop, or `3283/PROTOCOL.md` | it is the first thing a scene has that a figure does not |
| "the frame is set by the subject": measure the subject, then choose px/cm | the method's docs, not one comment in `seated/world.py:14` | I framed twice |
| hands at 1:1 are ~30 px minimum; below that, draw a pad | `3283`'s limits section | two builds lost to a ladder of fingers |
| a second mass at the coat's value will merge with the coat | the palette docstring | the far arm read as a wing |
| `check` needs Chrome; on a cairo-only host you must build your own look-loop | `9_IMPLEMENTATION.md`, where `check` is called *the* loop | the documented loop does not run here |

## Time per part (rough, build+look cycles included)

- reading the published entry + the manual slice: 18 min
- world/frame/joints + `cel.py` + `figure.py` (the plumbing): 20 min
- room + doorway + wet floor: 14 min, of which 10 was the wall-with-a-hole problem
- B + chair + drips: 12 min (two of them the unreachable-arm raise)
- A + hand: 16 min (three rebuilds on head/collar/arm)
- reframing and final iteration: 12 min
- docs: 8 min

## The one thing I got right only because I read someone else's numbers

The **px/cm scale**. `3283` uses 5.4 px/cm on a 900×800 paper for a 104×124 cm subject, and says in
`seated/world.py:14` that the frame is set by the subject. I copied that relationship (subject extent ×
scale = paper) rather than the number, and it is the only reason the figures in my last frame are the
size they are. A newcomer who types one absolute coordinate anywhere gets a picture that is correct and
unreadable.
