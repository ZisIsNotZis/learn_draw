# Round 10: four cold reads of r32

Plate: `artwork.png` in this directory, PNG `106f3bf87a82697f1895a13b18f7f495f14881d779bd093a70a27bd79fb52c95`, SVG `249235b40f1e7432f37e24c131962e6c7d7046a8d490aabd1577dbdfe6e8b91e`. Each reader received a copy byte-identical to that PNG and worked in a directory of their own with no context: no code, no README, no earlier round, no other reader. Their full answers remain in the local working archive (`.scratch/3446-r32-blind-{a,b,c,d}/ANSWER.md`). Excerpts below are included with the candidate. Each was asked to look at native size before magnifying, to say plainly when they could not tell, and to use a ruler for any number they stated.

## The question this round exists to answer

At normal viewing size, does the left figure read as taking the load from below while the right figure only steadies the far end?

## What all four answered, independently

**Who bears it.** 4/4 name the left figure, and each gives a pixel reason rather than a guess.

- a: "Both blue-sleeved forearms come up beneath the panel, with the hands overlapping its lower edge. The person on the right reaches down over the upper edge instead".
- b: "the near end is tucked close to their chest, with both blue forearms underneath and hands rising across its lower edge".
- c: "the panel crosses their chest, their elbows are bent, and both hands come up from below and overlap its lower edge (around (200, 163) and (230, 166))".
- d: "Both blue sleeves come up under the board, and the hands at x185–205, y155–181 and x219–241, y157–184 reach up across its lower edge."

**Who only steadies.** 4/4 name the right figure, from above. b cannot tell pressing from guiding; the other three read steadying rather than lifting. No reader finds a hand of the right figure underneath the load.

**Attached hands and arms.** 4/4 trace skin to sleeve with no gap: a "near (195,182) and (230,184)", b "near (194,182) and (225,185)", c "at x=200 the sleeve begins at y=181 and at x=230 it begins at y=184", d "near (195,182) and (230,184)". Two of them say the overlapping sleeves make the two forearms hard to separate, but none calls a hand a decal or an island. That is the defect all four named in round 9 and it is gone from their reports.

**Two hands, not a stamp.** All four see the pair as different shapes and get the asymmetry the right way round: a "the leftmost has the taller tip on the left, and the other is broader and more stepped"; b "the taller tip is on the right"; d "the taller tip is on the opposite side from the taller tip of the other hand". Round 9's "near-copy", "two flat identical mittens" does not recur.

**Not yet landed.** All four report the dark strip above the trestle and identify it as the likely destination. a measures y≈182–183 versus y≈190–191 at x=515; b, c and d find about 8 px between outlines at x=530. Several note that the strip can make the state of contact ambiguous.

## What no reader gave me

**The fingers.** 4/4 still describe each left hand as one joined mass with notches at the tips, not as separate fingers: a "at full size the left hands look like mittens", b "each hand is one joined mass below them; I can't make out individual fingers beyond those tips", c "one connected mitten-like mass with notched tips", d "the left-hand tips look like blunt tabs rather than fingers curling around an edge". That limitation is not fixed. The user's criterion for this round was where the hands support from, and that is now answered 4/4; the finger articulation is a separate, still-open item.

**The right hand's grip.** The exact finger placement also remains ambiguous on the right. Readers identify the contact from above, not a right forearm supporting the beam from underneath.

## Reproduce the geometry

`probes/ledger.py evidence/r32` (from the handoff directory) independently measures the fitted lower edge. It finds 82.4% and 76.8% of the carrier hand masks below that edge, with skin crossing in 12 and 14 columns. The guiding hand mask is 86.6% above its fitted edge. The saddle gap has a median of 10 px. These are raster checks, not scores for whether the hands read.

Four reads are a check on this plate, not a population estimate. A still does not establish the direction of motion. `README-r22.md` and `READERS.md` document earlier plates separately.
