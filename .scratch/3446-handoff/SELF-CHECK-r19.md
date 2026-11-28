# Self-check of r19 at 1:1 — written before any blind read existed

This is the author's own reading of `evidence/r19/artwork.png` (700x470,
png sha256 `1b8b075548f02d311e0989b5ca184ca58f9d6e585f7bf87604540ab45ad070e1`), looked at in a viewer at
normal size first and then in three crops (`look/d_full.png` 1:1, `look/a_trestle.png` 3x,
`look/b_receiver.png` 3x, `look/a_grip.png` 5x, `look/c_left.png` 3x).

It exists so that the blind read, when it arrives, can be compared against a stated pre-judgement rather
than against a story written afterwards. Nothing below was edited after the blind read landed.

## The three questions, answered by me

1. **Who bears the load.** The figure on the left. Three independent cues, in the order I notice them:
   his trunk leans back over his heels, his head sits *behind* his hands, and both of his hands come
   out from under the beam's lower edge — the beam's own contour crosses his forearms, so the arms are
   behind the load and only the hands show. His shoe spreads on the floor. Confidence: high.
2. **Who only steadies.** The figure on the right. He is upright, his weight is over his own feet, and
   his near hand is at the beam's top corner with the fingers over the edge while his other arm hangs
   empty at his hip. Nothing of him is under anything. Confidence: high, with the doubt in Q3.
3. **Where it will go.** Down and to the right, onto the trestle, whose saddle is directly under the
   beam's right end with a visible sliver of air between them. The beam's grain line and its axis both
   run down-right. Confidence: high that the destination is the trestle; medium that a viewer reads
   "not landed yet" from the gap, because the gap is only ~10 px and a wall shadow sits in it.

## What I judge weak, in my own picture

- **The right hand is the weakest thing.** At 1:1 the guiding hand reads as a dark mitt lying on the
  beam's end corner. Its palm mass is above the top edge and its fingertips cross it, which is the
  arrangement the build asserts (`b_guide_palm_is_above_not_below: true`), but the visible contact is
  a corner touch rather than a flat palm — the camera is level with the beam, so the top face it is
  supposed to rest on has no area. This is the same class of defect the published slice kept hitting:
  a hand beside an edge says nothing, and here it is only half-over the edge.
- **The trestle is a triangle, not a trestle.** At 1:1 its two legs and the cross-brace read fine, but
  the saddle is a pale bar that floats slightly free of the legs, and the beam's wall shadow runs right
  through that joint, so "the empty saddle is the destination" competes with "the saddle is part of the
  shadow."
- **The left end of the beam has no end face.** It stops inside the carrier's chest with no cut face
  drawn. That is deliberate (a beam pressed against a chest shows no end), but a viewer who wants to
  measure the beam cannot see where it starts.
- **The grain line is a mystery mark.** One thin tan streak on the beam's face, at 1:1, reads as a
  scratch rather than as grain: there is only one, and it does not run the full length.

None of these four is a failure of the three questions; the first two are the ones I would fix next.

## Evidence that the picture is not lying about its own geometry

`build-report.json` recomputes each statement from the same joints the drawing is built from, and the
build refuses to write a PNG if one is false: `a_trunk_lean_deg 9.0`, `b_trunk_lean_deg 0.0`,
`b_guide_palm_is_above_not_below true`, `saddle_gap_cm 4.0` (9.6 px), `saddle_off_beam_end_cm 0.2`,
`beam_against_chest true`, both carrier hands `+3.0` in front of the beam and `+4.5 / +5.0` in front of
their own sleeves. `verify.py` reproduces the shipped SVG and PNG byte for byte in place and in a clean
room, and refuses to produce a PNG when the rasteriser is genuinely absent.
