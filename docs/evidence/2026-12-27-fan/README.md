# Can the free fingers read beside a loaded index? · 27 December 2026

69 reuses [acting](../2026-12-27-acting/README.md) 61. In
[release](../2026-12-27-unhold/README.md), readers preferred the
articulated open hand even though its new location contradicted the
teacher's arm route. Separate that change of route from the hand.

27 keeps shoulder, elbow, wrist, heel, index bend and loaded fabric
fixed. Rotate the metacarpal arch less about its radial edge. Keep
the index hooked. Fan the longer free fingers around the tangent of
the hanging edge below the contact. Lift the short finger away.
Round the pads and lighten both facing pen strokes at the web.
The earlier free spread followed the frame vertical and let the
longest finger slip behind a steeper fall in three hip placements.

## Test

A successful transfer needs a recognisable hand at the side. A
generic preference for the whole image cannot establish it. Ask
for independent native readings before showing a second plate.
Check fingers, position of the implied contact, confidence about
the far hand, identity and expression. Score both pictures. Changes
outside the hand reported by readers require coordinate checks.

Run `bash docs/evidence/2026-12-27-fan/replay.sh /tmp/new-fan`
in the worktree with an unused directory. Run isolate.py with
the acting and fan output directories as arguments. gaps.py checks
horizontal intervals between projected free finger banks from
the first bend until the shorter finger ends. Subtract pen widths
projected along the scanline at bank vertices. These approximate
margins omit raster antialiasing and varying join shapes.

Both builds without reference agree on SVG and manifest body, both
checks on the native PNG. 11 tests in 216 s. SHA-256
`f940d89faaf1c75c1e4b5902a8184549326cfd8f8c17f232006c26d6f101d8e4`.
F1 / colour distance 0.431 / 27.4 → 0.433 / 27.4. None of the
three flagged regions, at (896,960), (960,640) and (704,256),
covers the changed hand.

939 native pixels differ, all within x791–881 y824–915 inclusive.
The isolation test initially reported an arm change. One subdivision
point moves along the same segment from (796.10,824.39) to
(790.93,832.04), within 0.000008 of that line in each export.
The test now requires collinearity and fixed endpoints. Only the
palm and fingers have other fill changes.

Heel clearance passes 27 poses. At nine hip placements the index
retains its shared contact knot and 37–40% of projected area is
visible. The other three fingers are fully exposed. Estimated clear
intervals at the tested stations are at least 1.13 units. On y899
the compiled free fingers occupy x859–863, 867–871 and 874–878.
Near x665 on y675 the supposed far hand is still shirt, while
the far forearm is at x582–606.

## Reading at native scale

Two fresh Luna readers saw one draft each, then exchanged them.
The first saw a lowered hand without separated fingers in 69.
The second saw several fine fingers touching the skirt in 27.
Both picked 27 for clearer fingers, with similar identity and
slightly more credible contact. Neither could tell whether the
sitter was arranging the cloth. Both put the far hand out of view.
The free reader first reported a subdued seated figure looking
down, then found the expression too frontal compared with the
teacher. They flagged upper lash and lower eye detail, broad
outer locks, a rigid torso and chunky foreground boundaries.

Both calibrated readers also chose 27 for finger clarity and
slightly better resemblance. A counted fingers on both, B only
on 27. B still failed nose/mouth. Both put a hand near the placket
and failed the panel crossing. A stressed pose and scale, B the
arrangement of arms. Neither recognised the exact expression.
Do not move the near hand to the chest. The controlled release
showed how that can bias the comparison. Do not infer a need
to scale from the apparent head size alone.

All three scoring readers located the sitter, shard and mint tip
x717 at both tolerances. Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-27-fan/checklists.txt`.
Only D on 69 differed by two. The third reader confirmed all five
bits, no expression match, locating the nose near (657,317) and
mouth near (680,352). Their hand was at the shirt. Retain this
observation in the count, with the ownership caveat.

* 69 after arbitration 4 / 4 / 5 / 4 / 4 / 4.5.
* 27 direct pair 4 / 4.5 / 5 / 3.5 / 4 / 4.5.

Different aggregation on D reverses the comparison despite neither
paired reader lowering D for 27. Both identified the same major
pose concerns across versions. Keep 27 as a construction gain,
without promotion or a claim of better overall quality.

## Where to look next

The compiled near cheek accents start at (768,267) and (765,273).
They are just below the lateral corner. The teacher has dark
detail lower along that bank. The two lower lid strokes in the
model follow fixed sample indices on a nonuniform arc. Study the
actual turns of the opening, weight of the outer fan and visible
light beside the iris together. The nose and mouth are present.
The mouth already has more dark samples than the teacher in the
look/light.py window. More ink alone is a weak explanation.
