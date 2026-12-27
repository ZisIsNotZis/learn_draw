# Release the selvedge · 27 December 2026

86 reuses [acting](../2026-12-27-acting/README.md) 61. In 53 the
sitter releases the cloth and opens the hand across her lap. Same
head, attention and shoulder socket. Solve the elbow from a new
shoulder-relative wrist target and the two original projected lengths.
Follow the upper arm with the cuff and the lock it guides. Bisect
the turn at the elbow, then rotate cross sections into the forearm
frame. Let the palm widen and the four fingers separate. Transport
both ends of the radial edge into the lifted thumb. The first
independent thumb section flipped at the web in a smoke test.
Building from the real root corrected the inversion. Remove the
pull and its crease when no finger holds the cloth.

These are two endpoint poses. No swept-motion or force claim.
An open hand over the lap is not the original prop exercise.

## Verification

Run `bash docs/evidence/2026-12-27-unhold/replay.sh /tmp/release`
with an unused path from this worktree. The isolated driver uses
hand topology and visibility in place of the two tests that demand
a hooked finger. release.py checks three chest turns × nine hip
positions against the same rig with reaching off. Both projected
bone lengths agree within 1e-7. The wrist travels 143–171 units
(157 at rest), the elbow 8 at rest. All 27 pass cuff displacement,
mesh orientation, shared seams, no transverse limb crossings, full
projected palm and digit areas, unbroken outer ink through the little
finger, and release of the loaded cloth knot. Ensemble checks pass.

11 tests in 178 s. Repeat isolated SVG, manifest body and check PNG
agree. 53 SHA-256 `8cb54f6311b59822499bdbd85ba220efdd912595af9fae4db8fbd3c7de438110`.
F1 / colour distance 0.431 / 27.4 → 0.424 / 28.9. The first report
box (768,768) lies along the former forearm. The other boxes cover
the lower right (896,960) and near eye (704,256).

## Seeing a hand versus following an arm

Two independent Luna readers, each seeing one native plate before
exchange, agreed on identity and the change in arm direction.
A saw a lowered arm with an uncertain endpoint in 86, then fingers
spread across the waist in 53. B first saw two hands folded in 53,
then a separated pair in 86 with uncertain support. Each preferred
the second for plausibility. The free reader also saw two hands
together in 53, then a compact mass of hands and torso, bulky hair
and less expressive eyes after comparison. No one established a
deliberate reaching intent. The apparent second hand still comes
from shirt and waistband. At y675 the far arm ends at x606 and
x665 is near blouse. At y710 in 53 the second finger occupies
x634–666, palm 666–715 and forearm 715–814. At y730 a gap of
about 13 units separates ring and little finger.

Both opposite-order scoring readers favoured 53 for resemblance,
citing a hand at the torso. Yet the teacher's near arm runs from
navy cuff (890,615) through pink (892,651) to pale (892,680).
Follow the pale strip between the contours through (871,722),
(847,755), (819,797), (811,827) and back out to (846,889).
Those last five samples span RGB 208–218,219–224,204–208.
The pale waist at (675,711) is also similar in colour. The new
arm crosses that waist and abandons the visible descending route.
Readability of the fingers can mislead a fidelity judgement.

Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-27-unhold/checklists.txt`.
All three scorers located the sitter, shard and x717 mint tip at
both tolerances. B confirmed five C items plus a separate intentional
contour bit. C and F required a third independent read. That reader
questioned the far shoulder connection only in 86, despite the
unchanged far arm. Both contours felt boxy. Final vectors:

| Plate | Identity | Figure | Silhouette | Features | Depth | Style |
|---|---:|---:|---:|---:|---:|---:|
|86|4|4.5|3|3.5|4.5|4|
|53|4|5|4|4|5|4|

53 meets the numerical thresholds in this panel but changes the
action. A's primary concern includes anatomy and framing, B's the
forward gaze. Neither found the shy expression. No submission or
promotion. Retain the open hand as a control for legibility. Test
the fan and visible web spaces on the descending arm while keeping
the index contact. The result here cannot isolate the contribution
of pose, projected finger spacing, or the new silhouette.
