# .scratch/3284-door — a doorway, a chair, and a hand on the open leaf

One 470×760 cel picture: after rain, a person carrying a chair in both hands steps through a bright
opening, and a second person stands a stride back in the room with a hand on the open leaf, holding
the door for them.

**Entry — from the repository root, one command, no arguments, no browser:**

```bash
.venv/bin/python .scratch/3284-door/verify.py
```

It rebuilds the shipped frame twice (in place, and from a copy of only `build-door.py`, `door/` and
`vendor/` in an empty directory), rebuilds the rejected follow-up frame from `rejected/r34-src/`, and
compares all of them against the committed PNG/SVG. `PASS` / exit 0 only on a full match.

![the frame](evidence/r32/artwork.png)

## The shipped frame

`evidence/r32/` — SVG `6ab48808…`, PNG `23a79a85…`, 117 pieces, 2,425 faces, 168 depth-resolved paths,
no strokes, no clip, no paint order. Rasterised by `limb.raster` (librsvg-2 via cairo); no browser is
involved and no image is read. Needs `.venv/` at the repository root with `numpy`.

Two people who had not seen the source, the prose, or each other's notes were shown that PNG alone and
asked the same seven questions. Their full reports are `evidence/r32/READ-e.md` and `READ-g.md`,
reproduced unedited — so their headers still name the path the PNG had before it was published here,
and their hashes are the check that they read this PNG.

**What both got, from pixels only.** A wooden chair, carried, both hands on the back rail, legs
hanging clear of the ground ("not a guess", `READ-e`; "Not a guess", `READ-g`). One doorway and one
continuous floor — both traced the sill row by row and found the same values on either side of the
jamb. Both put the pale figure **outdoors**, and both put the dark figure in the **bright** field,
which is the opposite of the author's intent (`§10` finding 1). Both measured the hand on the door as
**not closing on anything**: fingers stopping beside a brass fitting that projects past them
("a hand in front of a brass plate", `§10` finding 2).

**What they disagreed about — the part that matters.**

| question | `READ-e` | `READ-g` |
|---|---|---|
| who makes room | the pale figure, "moderate-to-good confidence", down to 70/30 on the hinge-side contradiction | **refuses**: "I cannot say that from the picture's staging. I can only say it from a thin gap in the architecture, and that is a different thing" |
| dark figure moving | arriving, "a considered guess" | leaving, "guess, but a fairly confident one, ~70%" |
| the pale figure's stance | stopped: standing foot flat, other toe just lifted | mid-stride: heel down, toe lifting |
| rain | a guess — the slivers could be curtain edges, the far side is dry | "now", supported by three open puddles on the boards |

So the frame reliably carries **a chair, a doorway, a floor, and a hand put on a door leaf**. It does
not reliably carry **who is letting whom past**: the two readers differ on that, and on which way each
body is walking. That is the deliverable — the picture is legible as a scene and unproven as a
courtesy. `§10` lists the measured causes and which of them were left in on purpose.

## The rejected frame, kept because it is evidence

`rejected/r34/` is a later build that moved the brass onto the leaf's free stile and laid the pale
figure's boots flat. Two fresh cold readers found the grip **worse** — "a hovering yellow dot beside a
flat hand" — so r32 stayed the shipped frame. `rejected/r34-src/` rebuilds it byte for byte
(PNG `c24fce10…`, SVG `e64b306b…`); `rejected/r34/READ-h.md` and `READ-i.md` are the reads that
decided against it, and `READERS-ON-THE-FRAME.md` §10 has the reasoning. The lesson kept at the line
that matters: **moving a symbol to the right place is not drawing contact** — draw the curled fingers
and the shadow under them first, place the brass last.

## Files

| path | what it is |
|---|---|
| `verify.py` | the entry point: rebuilds everything and compares against the committed PNG/SVG |
| `build-door.py` | the build: pieces → `vendor/vector_visibility` → SVG → PNG via librsvg |
| `door/world.py` | paper, joints, one depth per piece, all coordinates in centimetres |
| `door/cel.py` | cel builder: one closed outline per piece, one depth, one shade cell, one ink backing |
| `door/parts_room.py` | the room, the opening, the open leaf, the threshold, the wet floor |
| `door/parts_b.py` | B, the person entering, and the chair |
| `door/parts_a.py` | A, the person giving way, and the hand on the leaf |
| `vendor/` | `vector_visibility.py` and `limb.py` copied unmodified; hashes in `vendor/PROVENANCE.md` |
| `evidence/r32/` | the shipped frame and both blind reads of it |
| `rejected/r34/`, `rejected/r34-src/` | the built-then-rejected follow-up, its reads, its source |
| `READERS-ON-THE-FRAME.md` | reader claim → change, the whole revision history, and §10 on what is still wrong |
| `REBUILD.md` | the entry, the hashes, and what a run needs and writes |
| `NOTES.md` | the frame in fifteen lines |
| `FRICTION.md` | what the method made hard, written against the method, not the picture |

Only r32 and r34 are kept as images: r5–r33 were build-and-look steps, their PNGs are regenerable
from the reasons recorded at the line, and keeping all of them would have tripled this directory. The
part of the history worth publishing is the prose in `READERS-ON-THE-FRAME.md`, which keeps every
reader claim and the change it caused.
