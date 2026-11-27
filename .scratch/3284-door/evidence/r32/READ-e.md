# Cold read — r32

**Image (only file opened besides my own crops):**
`/mnt/d/vibe/learn_draw/.scratch/3284-newcomer/attempt-c-chair/evidence/r32/artwork.png`
470x760 RGB, 59197 bytes
**sha256:** `23a79a852e720c740b1804382c1685f0e1197a3b9c63ff6d11d1d73d42796cc3`

## 1. What is happening?
A person in a dark hooded coat stands inside a bright, pale room on the left,
carrying a wooden chair upright against their chest, moving toward the doorway at
frame centre. A second person in a pale long coat stands just outside that doorway
on the right, facing left into the room, one arm reaching out with the hand laid on
the dark open door leaf near its free edge.

Reading: **one arrives with a chair, the other holds the door open for them.** The
gesture pair (chair carried / hand on door) is clear; the direction of travel is the
part I am least sure of — see 4.

## 2. Anyone carrying or holding something — what?
Two things.
- **Left figure carries a wooden chair**, upright, seat against the chest, backrest
  up at chest height, four legs pointing down and fanning behind the thighs. Both
  hands come round the sides and grip the top/back rail — two small brown finger
  clusters visible at the upper corners of the back. Legs end in mid-air with no
  ground contact, correct for carrying. **Not a guess.**
- **Right figure holds the door:** flat hand on the dark leaf beside a small yellow
  knob (knob bbox x238–245, y368–383). The fingertips touch the knob's right flank,
  but the hand hangs *below and outside* it, fingers pointing away, no wrap, cuff a
  pale blob. Reads as "hand laid on the door", not "hand closed on a knob".
  Confident it is a hold, moderate confidence about the mechanics.
- No bag, umbrella or other carried object on the right figure; the small pale
  square at hip height and the patch on the shin are flat colour blocks.

## 3. Which one is making room for the other to get past?
**The pale-coated figure on the right** — moderate-to-good confidence.
Tells: their standing foot is flat and planted with the other toe just lifted (a
stop, not a stride); both feet are outside the door frame, on the darker floor
strip; their body is turned side-on to the opening rather than square to it; their
arm is extended across the gap to the door edge; and the leaf is on their side, so
holding it back is work done there.
Weaknesses: the arm is bent and the hand hangs, so it reads "resting on" as much as
"holding open"; neither figure is visibly mid-crossing; and the hinge side is
contradictory — small yellow strips at x217–218 (leaf's left edge, reads as hinge
plate) while the yellow knob at x≈241 is on the same left stile, which cannot both
be true. If the x241 yellow is the knob then the hinge is on the right, the leaf
swings away from the pale figure, and "making room" gets much weaker. I put this at
about 70/30, not more.

## 4. Dark-coated person: arriving or leaving?
**Arriving — a considered guess, not a certainty.** For it: they face the bright
doorway and the other person (head and nose turned toward the opening); the chair is
carried on the front of the body, which is how you carry a chair *into* a place.
Against it: they are entirely inside the bright field already, which in a standard
picture would be the lit room and could equally be where they are leaving; the chair
position does not discriminate.
To be sure I would need a visible hinge/swing direction, a threshold under the feet,
or a one-sided prop (doormat, wet floor only outside, drips only outside).

## 5. Rain — now, just now, or neither?
**"Just now" at best; I would not call it raining now. Weak and ambiguous evidence.**
I see four pale tapered slivers hanging from the top of the bright field (x≈70–170,
y≈40–150), all vertical; two small pale specks at hip height on the bright field
(x≈178–200, y≈465); and two pale grey-blue oval marks on the floorboard strip
(x≈175–190 and x≈375–415, y≈753). Same visual language as drips and damp spots — but
they occur only on the *left* of the door, in the bright field. The dark field on the
right, where the "outside" figure stands, has no rain, no wet floor, and a dry coat.
The slivers could equally be curtain edges or light streaks. **Guess.** To be sure I
would need streaks or wetness on the outside-of-door side, or a wet shoulder.

## 6. One floor and one doorway, or two pictures pasted?
**One floor, one doorway — not two pasted pictures.** Measured: the light brown top
edge of the floorband is unbroken at y≈736–740 from x=0 through the door to x=470
(same colours, 147,140,130 → 111,100,85 → 125,108,87, either side of the jamb); the
darker floorboards below (75,63,54) run full width; the door's bottom edge sits on
that same y≈739 line as the wall base both sides.
Two oddities that made me doubt it, both internal to one picture: the left figure's
ground is a raised dark-brown wedge topping out at y≈706–730, ~30 px above the floor
line, while the right figure's soles land at y≈739 — so they are not on the same
ground plane (the left reads lower/closer, a step or plinth); and the left shoe
leaves a dark blot on the floorboards (y≈752) while the right shoe casts nothing.

## 7. Weakest single thing, and why
**The left figure's legs and feet.** They read as two separate dark shapes: the near
leg ends in a shoe at y≈735, the far leg continues past the floorband and ends in a
splayed dark mass at y≈730–740 whose left side juts past the knee, and there is a
second brown wedge with no shoe attached. At 7x (`R_shoes`) the near shoe is a flat
blob and the far foot is simply absent. It is where a viewer's eye breaks the picture
and starts asking "where are their feet?" — and it also weakens 4, because you cannot
read a forward step if you cannot find the feet.
Runner-up, independent: the knob/hinge-side contradiction in 3. Second runner-up: the
pale figure's hand floating below the knob instead of on it.

## Extra: the space between the two people
It is a **doorway**, not empty ground — the dark open leaf stands edge-on through the
gap (x≈217–263) with the grey jamb behind it (x≈271–305), and the two figures stand
on either side of that opening. Either could walk through it, but only by passing the
door edge the pale figure is holding.

## Crop recipe (file, box x0,y0,x1,y1, zoom)
All from `evidence/r32/artwork.png`, PIL, nearest neighbour.

| name | box | zoom |
|---|---|---|
| A_hand_door | 220,330,320,420 | 6 |
| B_threshold | 30,680,320,760 | 4 |
| C_heads | 100,80,370,240 | 4 |
| D_chair | 50,330,220,600 | 3 |
| E_floor_right | 270,680,470,760 | 5 |
| F_drips | 50,30,200,150 | 5 |
| G_between | 190,90,340,760 | 2 |
| H_chair_hand_left | 60,420,180,560 | 6 |
| I_doorblade | 200,60,300,700 | 3 |
| J_feet_left | 20,600,220,760 | 4 |
| K_hand10 | 228,338,300,400 | 10 |
| L_gap | 180,55,345,745 | 3 |
| M_step | 15,655,250,760 | 6 |
| N_top | 0,0,330,120 | 4 |
| O_hinges | 205,180,275,590 | 5 |
| P_arms | 30,180,220,480 | 5 |
| Q_chairhands | 45,420,190,480 | 8 |
| R_shoes | 20,690,220,760 | 7 |
| S_rightbody | 300,90,470,760 | 3 |
| T_grip_left | 45,395,200,455 | 8 |

## Opened nothing else
I opened only the one named PNG and crops I generated from it. No code, build script,
README/NOTES, build report, other revision, other evidence directory, or directory
listing; wrote nothing outside `.scratch/3354-reader-e/`.
