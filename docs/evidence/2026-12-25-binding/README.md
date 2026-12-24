# The rear lip and the reach of the sleeve · 25 December 2026

At the [elbow](../2026-12-25-elbow/README.md) the teacher still shows
a dark edge at y655. Does the sleeve need to descend, or is its
opening too flat? Start both studies from plumbarm so the arm follows
the cuff normal and the wrist stays on the skirt.

* Deepreturn drops the back of the opening by half the width of the
  band instead of just over a quarter. Both corners stay sewn shut.
* Freehang keeps the original opening but projects the near sleeve
  with half the torso yaw. Its puff, cuff, elbow and guided lock move
  together. This varies apparent reach, without fixing bone length
  in space. The elbow moves down 17.4 units while the wrist stays put.

| Sample | Lowest visible lining y | Lining area | Shaded arm | Lit arm | F1 / colour distance | PNG SHA256 prefix |
|---|---:|---:|---:|---:|---|---|
| 974 plumbarm | 643.2 | 215.6 | 1787.2 | 7043.9 | .318 / 39.6 | a0d44d1b0467 |
| 978 deepreturn | 652.2 | 412.6 | 1787.2 | 7043.9 | .318 / 39.6 | 100048e75f13 |
| 979 freehang | 660.6 | 215.6 | 1787.2 | 6499.7 | .318 / 39.8 | 28fe9b030dbd |

Areas are projected square units of clipped SVG fills before screen
effects. A lower rim can leave exactly the same skin visible. Only
the lining and its contour change in deepreturn. Freehang shortens
the projected forearm, while changing hair overlap and puff shape.
The cuff depth alignment also carries the near shoulder from z=.30041
to .29754 at 31°. Across 26–36° the upper shirt and both falling
panels change depth but keep their projected vertices. Changes in
visible fills do not imply changes to the underlying cut.

All eleven turns preserve both cuff joins, the visible arm contour
and hair clearance. No shirt crossing or broken placket detected.
The arm also passes the eight displaced hip checks without crossing
other surfaces or detaching at the wrist.

## What readers could distinguish

Fresh Luna pairs saw opposite orders. At 3× (979/978/974 and reverse)
one preferred 974 and 978 together for the opening. The other chose
979 for the arc above it. At native size (978/974/979 and reverse)
one tied 978 and 974 ahead of 979. The other tied all three and
described a rightward forearm that conflicts with the measured
elbow-to-wrist direction. Neither comparison supports moving the
whole sleeve to correct perceived arm length. The new rim gives a
larger dark return without a demonstrated improvement in gesture.

Both whole reads still flag face shape, layered hair, arm attachment
and broad changes to the skirt. With margin, the automatic panes
cover hair/cuff/arm, cream fold/skirt and skirt front/lining. Neither
a hat nor a shoulder occurs in the second window. No promotion.
Keep bankfront as the wider control. Retain deepreturn as a local
construction option. Stop tuning the cuff. Test the broad seated
gesture with the complete head, torso and lap visible together.

Run `bash docs/evidence/2026-12-25-binding/review.sh` from the worktree.
Both new isolated builds repeated their full PNG byte for byte.
Both sides of all six comparison plates matched the source crops.
Deepreturn passed 11 tests in 183.084 s and freehang in 183.550 s.
