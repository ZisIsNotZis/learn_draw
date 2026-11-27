# NOTES — the frame in `evidence/r32/`

470×760, 117 cel pieces, 2,425 faces, 168 visible depth-resolved paths, no strokes, no paint order.
Built by `build-door.py` → `vendor/vector_visibility` → SVG → PNG via librsvg; four runs, one from a
source-only copy in an empty directory, and all of them match the shipped files byte for byte
(`REBUILD.md`).

A doorway after rain. B, in a dark coat and cap, leans into a step through the bright opening,
carrying a chair in both hands — shoulders 6 cm ahead of the hips, trailing heel off the boards.
A stands a full stride back in the room with a hand closed on the door's knob, holding the leaf open.

How r32 got there (r26 → r32), each step a whole-frame change made after a cold read:

- r26 was read as "two people who stopped to meet each other". The cause was measured, not guessed:
  B's trunk was vertical over B's hips, so a figure crossing a threshold was drawn standing in it.
- r27/r28 put light on the room side (the wall rakes and the boards catch the doorway) so the space
  between the two people exists as a shape at all. Before that it was flat dark wall and there was
  nothing for a person to be making room *in*.
- r28 also restored the knob, which r25's edit had dropped while `build-report.json` kept reporting
  it. The hand now closes on brass instead of on a bare edge; the 8× crop shows fingers over it.
- r30 moved A another 14 cm back with the hand still on the leaf (an attempt, reverted, on a turned
  boot: it rendered as a shapeless lump, so the stance fix is the lean + distance, not the toe).
- r31 leaned B into the step and lifted the trailing heel; r31b rebuilt the neck bridge from the
  shoulder and head instead of from the hip, because the first build showed a bare square of coat
  beside the hood on the bright outside.

Every "reader" in this file and in `READERS-ON-THE-FRAME.md` is an **independent AI agent**, started in
its own directory with one PNG path and the same coordinator-written question list, and told to open
no other file. No human has read these frames. The questions name the elements (a carried object, a
door, rain, who gives way), so the reads test whether the picture answers those questions, not what an
unquestioned stranger would say.

What two such readers got without any prose, on the r12 round — kept because it is the
chair-claim evidence. The r32 round, which is the one that counts for the shipped file, is in
`READERS-ON-THE-FRAME.md` §10:

1. **One figure holds a chair — pass.** Both named it a chair at first glance: backrest with slats,
   hands closed on the rail, four splayed legs. Earlier rounds read "window sash", "crate", "side
   table" — the fixes that ended that are in `READERS-ON-THE-FRAME.md` §7.
2. **One figure is inside, one is at the threshold — pass.** The bright opening does that on its own.
3. **Who gives way — now carried by the body, not the hand.** Three rounds of readers split on an
   air-gesture, in every hand shape tried. The frame's answer is no longer a gesture: A holds the
   open leaf and stands a stride back, while B leans a step through the opening. Of the two r32 readers,
   one gave that answer at 70/30 and the other refused it and read two people passing
   (`READERS-ON-THE-FRAME.md` §10) — so the yield is carried for one reader and not for the other.
   Both measured the grip as wrong — the knob sits mid-leaf, so the hand reads as a palm on a brass
   plate — and that is recorded there as an unfixed defect, not as a pass.
4. **Rain — weak, and deliberately thin.** Tapered streaks inside the bright opening, and water on the
   boards. Every white mark that had to sit on dark cloth is gone, because at this scale it read as a
   seam before it read as water.
5. **Direction of travel — leaning, not stated.** B faces the opening, leans into a longer stride and
   the trailing heel is up; reader-e still called arrival a considered guess and reader-g called
   leaving at ~70%, and they are both right to hedge: there is no swing arc and no wet/dry difference
   under the feet. r26's raised heel at 1.4 cm
   was invisible and is why r31's lean came first — a heel alone does not read.

**The fix I built after this frame, and why it is not the frame you are looking at.** r33 moved the
brass knob onto the leaf's free stile (where a knob belongs) and turned the hinges to iron; r34 also
flattened A's boots and pointed them at the door. Two fresh reader agents, each given only the r34 PNG:
one measured the grip as *worse* — "a hovering yellow dot beside a flat hand" — while the other did not
name the hand at all; the walking reading simply moved from the lifted toe to the leg. Evidence and both reads: `rejected/r34/`, `rejected/r34-src/`.
The lesson is mine to keep: nobody in three rounds has failed to see the door, they have failed to
see a hand *close on* it, and that is a shape problem (curl, contact shadow), not a placement problem.

What reader-e got from `evidence/r32/artwork.png` with no prose, in its own words: one person carrying
a chair through a bright opening, a second person holding the door for them. Reader-g got the same
scene and refused that sentence, reading two people passing with the dark figure leaving. What both
still argue about, and the honest limit of this frame: which side is inside; whether the pale figure
is stopped or mid-step; and whether the hand is touching the knob at all.

The friction this picture cost me, written against the method rather than the picture: `FRICTION.md`.
The maps: `READERS-ON-THE-FRAME.md` (reader claim → change), `REBUILD.md` (exact entry and hashes).
