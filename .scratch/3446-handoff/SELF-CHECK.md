# Self-check of the shipped frame (r21) at 1:1

Shipped: `evidence/r21/artwork.png`, 700×470, 43241 bytes,
png sha256 `15dfb36075e20c2d1d22e448a049d82e0ccff971f6a718fc673c7a57eebde330`,
svg sha256 `db1ae51b50c3189e0fd3f4b7b22c8ba877133e3f5394793114cc772d178a2b89`.

Looked at at normal size first, then in magnified crops. Those crops were working files and are not
shipped; regenerate any of them with `probes/crop.py`:

```bash
.venv/bin/python .scratch/3446-handoff/probes/crop.py \
    .scratch/3446-handoff/evidence/r21/artwork.png /tmp/hands.png 150 150 290 220 7
```

(the crop names used below map to boxes: `chk_hands` 150,150–290,220 at 7×; `chk_palm`
460,90–530,140 at 7×; `chk_saddle` 480,170–560,215 at 5×; `chk_barm` 460,60–560,130 at 7×;
`chk_lend` 40,140–140,320 at 6×). Written before the
r21 blind reads landed; §Appendix keeps the earlier r19 reading verbatim, because a pre-judgement that
gets quietly rewritten is not a pre-judgement.

## The three questions, answered by me

1. **Who bears the load — the left figure. Confidence: high.** His trunk leans back over his heels
   (−16° measured toward the load). The beam's lower contour crosses both forearms: the sleeve stops at
   the beam's dark under-edge and only the two hands emerge below it, fingertips up, knuckles under the
   load. That occlusion is the first thing I see — but it is NOT the cue r19 lacked: measured, the
   beam's lower contour crosses the forearms in all three revisions, so this cue does not separate
   them. What separates r19 is the missing ARM between the hands (`carrier sleeve`, 6/30 vs 30/30).
   The beam's
   mass is also in the right place — its centre is 61.9 cm outside his stance, which no one can hold
   comfortably, and the drawing answers that with the lean and the chest contact rather than with a
   second pair of hands.
2. **Who only steadies — the right figure. Confidence: high.** Upright (0.0°). One palm is at the
   beam's top edge with its mass above the line and the fingertips crossing it (`look/chk_palm.png`:
   the beam's top contour visibly stops at the wrist and resumes past the fingertips); the other arm
   hangs with a closed hand at the hip, carrying nothing.
3. **Where it will go — down onto the trestle. Confidence: high on destination, medium on
   "not landed yet".** The beam's axis tips 3.2° down to the right; the saddle is under its own end
   (0.2 cm off-axis) with a measured 11 px of air between the beam's lowest beam-coloured row and the
   saddle's highest row, and zero beam-coloured pixels in that band.

## What I judge weak, in my own picture

- **The carrier's hands are the weakest thing, and both readers who saw this frame said so.** At 10×
  (`look/chk_hands.png`) each hand is a rounded patch with three hairline notches; there is no wrist
  taper and no scalloped top, so at 1:1 the pair reads as two blobs under a board. d: "flat 20x14 px
  patches … no fingers, no wrist … the load looks unheld rather than heavy." c: "a floating cupped
  hand." I tried one fix (wider notches) and rejected it — see the section below. This is a defect in
  the drawing, not in the readers, and it is the first thing I would rebuild.
- **B's guiding hand is the second-weakest thing.** At 7× (`look/chk_palm.png`) it is a mitten with a
  crease, and its contact is 5.5 px of fingertips over the edge. It no longer reads as pasted on — the
  beam's edge does stop at the skin — but a palm resting *on* a top face is not what is drawn; what is
  drawn is a hand over the near edge. The camera is level with the beam, so the top face has no visible
  area. That is a compromise of the method, published in the build report
  (`b_guide_hand_depth_vs_beam_legend`), not a hidden flaw.
- **The hands' read is even weaker than their shape suggests because the hands are SMALL.** Each hand
  is ~21 x 16 px on a 700 px paper, i.e. about 1/3 the head's width. The stair slice's post-mortems
  say a hand must be wider than it is tall with three lobes; here the width is right and the lobes are
  0.8 px. This is one diagnosis, not two.
- **The trestle's legs do not join the saddle.** At 5× (`look/chk_saddle.png`) the saddle is a bar with
  a dark outline and the legs' apexes stop just under it; the beam's shadow passes across the joint, so
  "the empty saddle is the destination" competes with "the saddle is a dark bar in shadow". The gap
  reading survives because the bar is clearly a horizontal seat, but the joint is the second-weakest
  thing.
- **The beam's left end still has no end face.** It stops inside the carrier's chest, deliberately: a
  beam pressed against a chest shows no cut face. A viewer who wants to measure the beam cannot see
  where it starts.
- **The grain line is one streak** and reads at 1:1 as a scratch rather than as grain. Unchanged from
  r19; I did not fix it and am not claiming I did.

None of these is a failure of the *answers* to the three questions — every reader got the three
right — but the first is a failure of the *evidence* for the first answer, and it is the one I would
fix next.

## The fix I tried for the hands, and rejected

Both readers of the shipped frame described the carrier's hands as flat patches with no fingers
(reader d: "flat 20x14 px patches … no fingers, no wrist"; reader c: "a floating cupped hand"). That is
the brief's first question failing at the point where the weight should show, so I tried to fix it:
the fill-only finger notches were 0.56 cm x 0.9 cm (1.3 x 2.2 px) and rendered to 5 px in the hand
region (r19 had 12, r20 6 — a regression as the hands shrank).

I widened the notches to 0.84 cm (2.0 px) wide, reaching up to the silhouette's top edge, darker fill.
Result: 51 notch-coloured pixels instead of 5 — so they now definitely render — but at 10x the hands
read as **spiky lashes**, not fingers, because a 2 px notch in a 16 px hand is a hairline, and the
notch's own ink-free edges disappear at that size. It made the defect worse, not better.

Reverted; `evidence/r21` still reproduces byte for byte (`15dfb360…`). The rejection is recorded
because the measurement "51 px > 5 px" would have looked like progress on a dashboard and was visibly
worse in the picture. The hand needs a different construction (a wrist taper and a scalloped
silhouette, not notches cut inside one) and that is beyond what this slice should absorb now.

## Checks I actually ran on this revision

| check | result |
|---|---|
| `verify.py` (in place, clean room, no-rasteriser negative control) | `REPRODUCTION VERIFIED`, exit 0 |
| `probes/ledger.py` on `r19`, `r20`, `r21` | r19 **exit 1** (fails `carrier sleeve`, 6/30); r20 and r21 exit 0 with 4/4 rows. This is the check that corrected my own claim: the `carrier hands` row gives the same verdict on all three, so it never distinguished r19 |
| `ledger.py` A_HANDS widened from `(150,165,300,235)` to `(140,100,320,260)` | identical verdicts (44 cols, under=44). The box does **not** clip the r21 hands, which sit at y 165–180; widening to the whole figure picks up the head (15 `in_air` columns) and would only muddy the mask |
| every `evidence/rN/build-report.json` vs its own bytes | agree (inside `verify.py`) |

## Appendix — the r19 pre-judgement, kept at `SELF-CHECK-r19.md`

That file is the r19 reading copied out unchanged; this one was rewritten for the shipped frame. Two
things the r19 text got wrong, which the readers caught by measuring:

- it quotes `a_trunk_lean_deg 9.0`, r19's *inverted-sign* value — not a lean away from the load;
- it says the beam's contour crosses the forearms in a way that reads as a grip, which at 1:1 on r19
  it does not. Measured afterwards: r19's hand bbox is y 189–209 and the beam's lowest row in those
  columns is 186–192, so the hands hang BELOW the face rather than on it — the defect is not "painted
  on the face", it is that no arm is visible between the two blobs (`carrier sleeve` 6/30). Reader
  a's "too small, too close together, drawn in front of the board" is still the right reading.

Its four weak spots — "a dark mitt" for the guiding hand, "the trestle is a triangle, not a trestle",
the beam's left end with no end face, and "a mystery mark" for the grain line — all survive into r21 and
are restated above. That is the value of having written them down, and the reason the old file is left
in the tree instead of being edited into agreement with the new one.
