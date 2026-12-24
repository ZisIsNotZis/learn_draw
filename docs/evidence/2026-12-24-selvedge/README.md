# What meets the hand?

Keep **gripedge** for the pair of strokes visible in the teacher and
**prismturn** as the no-ink control. Readers could not rank the local
changes consistently. Two separate whole reads suggested sitting.
There is no proof that either stroke caused that reading.

## The second line

Check the teacher at (735,750), width 210, height 220. The diagonal
edge passes the fingers. A separate dark line begins near the palm
and falls almost vertically across the train. At y=878, 902 and 938
the inner mark crosses x≈825, 830 and 834. At the same heights the
outer mark crosses x≈827, 846 and 870. The two traces survive both
luminance limits in verify.py. A scan alone cannot label each trace,
especially where the fingers introduce more edges.

The old ink inventory has a ridge and three knee or hip lines on the
train. None follows this outer boundary. Give the entire last column
a free edge and let depth interrupt it. Test that line under both
foreground treatments. Then test the inner mark on its own and together
with the edge, with the newer foreground fixed.

| lights | edge | inner pull | study | F1 / distance | PNG SHA256 prefix |
|---|---|---|---|---|---|
| old | no | no | quillarc | .312 / 42.6 | 15fc3b196725 |
| old | yes | no | sidedark | .312 / 42.6 | abcb89f4722d |
| new | no | no | prismturn | .317 / 41.0 | 9cc04ea47cb2 |
| new | yes | no | sideglow | .317 / 41.0 | ed40dfee73db |
| new | no | yes | gripdent | .317 / 41.0 | 8aa52062a334 |
| new | yes | yes | gripedge | .317 / 41.0 | 49fa33590e5f |

## Does the pen follow contact?

At rest the interrupted edge returns at (824.6,868.5). Find the
fractional row of this edge at index knuckle height. Carry a pull
from that row toward the interior, drifting one column per five rows.
Split at every crossing of a row, column or triangle diagonal. The
line begins at (826.3,871.2) and ends at (835.0,972.4). This tests an
ink interpretation of the visible line, not simulated cloth tension.

At all nine hip positions the line stays on the train. Each segment's
endpoints share a supporting triangle. The pull root travels from
x821.3 to 831.2 and y863.2 to 879.2. The two visible banks of each of
the first three fingers begin clear of the skirt pen and end touching
it. Exact segment distances less both half-widths give minimum gaps
of 2.85 for the little finger and 0.67 for the thumb. The latter is
subpixel. A bound based only on sample spacing was inconclusive there.
Palm coverage ranges from 182.70 to 563.64 square units of cloth.
The cloth hides 133.99 to 141.77 square units of index finger.

## Independent readings

Two local readers saw the edge and light comparison in reverse orders.
Both saw more exposed, hanging fingers than in the teacher. One grouped
the newer light pair first. Neither identified a preference for the
edge. Two further readers comparing all four new-light studies could
not rank contact. They saw fingers close to the skirt but did not know
whether the hand pressed or grasped. The teacher also leaves this open.

Four full check reviews still found broad hair, simplified faces and
a flat or uncertain lap. The window at (960,576) covers hair, arm and
cuff. In sidedark the other two start at (448,960) and (640,960),
covering skirt under foreground light. No missing leg follows. In the
three other new studies (0,768) covers cream fold and train despite a
reported shoulder, and (512,832) covers train, apron and lining.

Four separate readers saw a single image apiece with the same question
about pose, weight and expression. Both gripedge readers saw sitting
or half sitting with the weight toward the right hip. Neither could
locate the support. Both teacher readers also saw sitting with possible
arm support and no definite contact point. The two gripedge readers
saw slight surprise and an open mouth. The teacher readers saw calm
with a flat or closed mouth. Compare the small resting stroke with
the filled ellipse before another eye study. Two observations per
image do not settle the figure gate.

## Replay

Run `bash docs/evidence/2026-12-24-selvedge/review.sh`. Each new
study passed 11 tests (175–195 seconds) and produced matching paired
renders. The native crops match the left and right sources. The
canonical SVG outside the three edge runs and one crease matches the
respective control. Their attributes also match across treatments.
