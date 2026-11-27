# Cold read — r6/artwork.png (reader-k)

Measured file: `/mnt/d/vibe/learn_draw/.scratch/3369-haul/evidence/r6/artwork.png`
sha256 `397ea372def84ca845c5f901fe668549b6c1aca37078baea6156fed6bc4a2277`, 56043 bytes, 640x700 RGB.
Coordinates are pixels, x right / y down, origin top-left. Method: exact-colour masks (skin /
pale face / tan band / grey underside) -> per-row and per-column extents -> NEAREST & LANCZOS
crops, boxes and zooms printed with each claim.
## (1) The scene, to a friend — FACT
Two workers are carrying a long pale board up a stairwell: the person in the dark blue coat,
standing on the upper landing at the left, has the board's low left end at hip height, and the
person in brown with a cap, standing two steps down at the right, carries the board's raised
right end against their chest.
- Board silhouette: x 96..461, y 195..391, rising to the right at ~21-23 degrees
  (top edge (100,200) -> (340,306) -> (430,325), slope 0.43 over the middle).
- Left carrier: head y 54..100, coat front edge x 45..95 from y 280 to y 340, both shoes flat
  y 480..490 (front shoe x 29..61, back shoe x 74..112) on the landing.
- Right carrier: cap/head y 237..280, shirt x 339..380 at y 420, shoes y 628..636, x 305..395
  on a lower step: about 145 px lower in frame than the left carrier's feet.
- Board midspan (x 150..360) hangs over open stairwell; nothing under it but a thin handrail
  post at x 190..200 and a rail at x 385..398.

## (2) The object — FACT what is drawn, GUESS what it is
FACT: one long rigid-looking slab. Left end is cut square-ish: nearly vertical edge at x=96
spanning y 195..236. Right end is rounded: crop (420,320,480,380) zoom 8 shows the corner
curving from (430,325) through (461,360) to (430,391). Face is two flat tones, (217,211,195)
and (206,200,185); a darker grey underside band (180,174,158) runs under the right end.
Two tan bands (189,178,148) run lengthwise and follow the slope: at x=200 they occupy y 273..282
and 294..305; at x=300 y 312..322 and 332..343; by x=380 only one band survives (y 334..339),
so the bands converge at the right end. Short grey dashes (~180,174,158) cross them near
x=215, x=280, x=345 (crop TEX (150,230,320,300) zoom 5).
GUESS: a board or panel blank — foam board, insulation panel, or a plain plank. I would not bet
on the material or the trade. I became sure it was ONE carried object (not two planks lying on
scaffolding) only when I saw the whole silhouette in crop (85,185,470,400) zoom 3: before that
the two tan stripes read as separate planks.

## (3) Hands relative to the object — FACT (geometry, not plausibility)
Both hands are drawn entirely BELOW the board's lower silhouette; neither covers a single pale
face pixel. Skin colours used: (154,108,82), (132,93,71), (111,78,59), (108,76,57).
Left carrier — one hand only, skin bbox x 89..123, y 251..291 (plus a thumb-like oval
x 97..107, y 251..259):
- the board's pale face ends (bottom edge) y 240 at x=100, y 245 at x=104, y 272 at x=114,
  y 277 at x=122; skin there spans y 252..282, y 254..284, y 274..291, y 280..280.
- so the whole hand sits 2..12 px under the edge; the gap is 2 px at x=109..120
  (e.g. x=114 pale ends y 272, skin starts y 274) and grows to 12 px at the topmost thumb
  pixels.
- fingertips stop at (122,280), 27 px inboard of the board's cut end at x=96. The cut end
  (96,195) is nowhere near the hand — roughly 55 px above it.
Right carrier — one merged skin mass x 398..431, y 367..393 (upper oval x 421..430, y 367..372;
lower fingers x 400..427, y 376..393):
- board's pale face ends y 362..365 for x 410..430; skin begins y 368..379, gap 7..17 px,
  closest at x=421 (pale end 362, skin start 368) and x=422 (362 / 369).
- fingers stop at x=431, 30 px short of the rounded end at x=461.
- CORRECTION: my first draft said the fingers cross the lower silhouette by ~20 px near
  x 422..428. The column dump refutes it: at x=428 pale face is y 325..365 and skin is
  y 368..384 — no overlap. What I misread as overlap is the grey underside wedge
  (180,174,158) at x 432..439, y 366..380, which lies just past the fingertips and in front
  of the dark ground. Same error risk on the left: what looks like a wrap there is the outline
  colour meeting the fingers at 1 px.
Consequence: the grip is implied by adjacency, not wrap-around. No finger is drawn on the near
face and none appears behind the far edge, so the board's thickness is never demonstrated by the
hands; if it "reads" as holding at 1x, that is why (crops RV (405,352,450,400) zoom 14, LV
(95,240,135,300) zoom 14).
## (4) Does anything say the object has weight? — NO (GUESS, my strongest guess)
Measured negatives:
- Top edge vs a straight chord x 120..330: the edge bows UP 4.5 px above the chord at x=248
  and 7.2 px below it at the left tip, i.e. a slight camber, not a downward sag. Depth grows
  from 65 px at x=120 to 76 px at x=240 and back to 71 px at x=320. A heavy board pinched at
  both ends should sag at midspan; this one does not.
- Left carrier: torso outline near-vertical (coat x 45..95 at y 280 and x 47..95 at y 320),
  arm dropping almost straight to the grip, both feet flat and side by side (x 29..61 and
  x 74..112, y 480..490). No counter-lean, no visible knee bend, no shoulder lift.
- No cast shadow under the board, no compression at either hand, and the far arm/shoulder of
  each carrier is hidden, so no tension is available to read.
What does weakly imply weight (GUESS): the right carrier stands with feet apart (legs separated
from y 540: runs x 290..345 and 351..383; shoes at x 305..324 and 354..371) and takes the high
end at chest height (pale face y 325..365 at x 420, i.e. 145 px above their own feet line),
and the load's centre (x~270, y~340) hangs over empty stairwell — both grips are the only
support. Net: the postures say "carrying", the drawing of the object says "weightless".

## (5) What I would change first — GUESS
Make the hands visible against the near face. Left: draw two or three finger segments crossing
the bottom edge onto the pale face between (104,242) and (122,262), thumb over the near face at
(100,250)-(112,262). Right: raise the fingers from y 378 to about y 352 and let the middle finger
overlap the pale end between x 430 and x 450, so the face is clearly in front of the palm; then
the grip reads as depth instead of contact. Second change: give the top edge 3-4 px of downward
sag around x=230..300 and drop the left sleeve 5 px, so the body stops looking like it is holding
a straight line of air.

## Confidence (what I would bet on)
Bet on: (1) the scene and who stands where; (2) one single rigid slab with a square left end and
rounded right end; (3) both hands lie below the lower silhouette, closest approach 2 px at
(114,272..274) left and 6-7 px at (421,362..368) right, with no hand over the pale face; (4) "no drawn
weight" — the no-sag measurement is the most reliable thing in this file.
Do not bet on: what the object is for or made of; the rounded blue mass on the left carrier's
left side (x 40..118, y 148..240, seam at x~70) which I read as a shoulder bag but could be the
forearm; and I found no second hand for the left carrier at all.

I opened only the assigned PNG (crops in this directory: A_left_hand, B_right_hands, C_ends, L10,
R10, TIP, TIP2, REND, TEX, WHOLE3, LFIG, RFIG, RV, LV, FULL2). I opened no source, build, note,
sibling-reader or other-revision file, and listed no directory.
