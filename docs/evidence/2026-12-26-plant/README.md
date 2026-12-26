# When a hand lands · 26 December 2026

[Unpin](../2026-12-26-unpin/README.md) failed to clarify the gesture by
exposing more of the same arm. Change the action itself. Can a reader
locate the hand, distinguish contact from suspension and tell whether
the protagonist puts weight on the contact? These are controlled
departures from the teacher. Do not score them for imitation or use
them as a new best.

## Construction and counterexamples

Keep the shoulder, chair-height knee supports, collar, bow, frame,
near grip and lights of [drape](../2026-12-26-drape/README.md).
Bring the far forearm forward. Bisect the projected elbow turn.
Carry five wrist stations into the palm and four web intervals into
finger arcs. A radial edge segment roots the thumb. In the loose
pose the wrist hangs above the binding and the fingers curl. In the
loaded pose, open the hand along the knee and move the heel onto
the rolled lip. Displace all skirt layers around this material point
with a smooth falloff scaled to the torso. The heel meets the lip at
(484.6,781.3) after a 5.76 unit depression. Loose heel (476.8,700.4).

* The first support on the pale facing led the palm and one digit
  through the raised lining. The rolled edge itself is higher in
  depth. Use its material vertex. A tight finger curl also reversed
  two tip triangles. Ease the curl and orient the thumb for the
  subject's right hand with the back toward the viewer.
* A narrow cubic depression reversed one long, thin train triangle
  at 26° yaw and hip offset (0,+8). Signed double area 3.656 to
  −0.074. Broaden the pressure field from .68/.44 to .88/.60 of
  chest radius and use quadratic falloff at the same peak drop.
* Both versions passed the 3 × 3 × 3 turn and hip matrix. The proof
  checks manifest, continuous wrist and finger roots, arm/hand
  winding, triangle crossings with other parts, unchanged cloth
  winding signs, sewn hem and heel equality. This is a projected
  reach with point contact. No fixed 3D bone lengths, force balance
  or finite pressure patch have been established.

## Blind first reads

One fresh reader per view. First collect spontaneous pose and contact
before any comparisons. A fifth reader saw 38 then 62 at native size.
The neutral views remove only the five final screen passes, because
they cover the entire loose hand but only about 40% of the planted
hand by opaque area. Both are measured before ink. The earlier
unpin result about zero light overlap applied to the old reach only.

|ID|Pose|Light|First read|F1|Distance|Native SHA256 prefix|
|---|---|---|---|---:|---:|---|
|38|loose|yes|hovering above skirt, overlap unclear|.347|33.2|b58bb718d843|
|62|plant|yes|resting on skirt|.348|33.2|3696db106488|
|77|loose|no|relaxed hanging hand|.335|42.7|cfa27de198bd|
|93|plant|no|resting on lap|.337|42.7|f28c8afd2a3c|

The paired reader distinguished hovering from resting but could not
tell pressure or finger placement. No first reader identified body
weight through the arm. The light-free reads preserve the distinction
in this small sample. Neither local contact alone nor a change in
finger spread demonstrates a shift of body weight.

After comparison, 62's reader saw a detached fan of oversized fingers.
The first enlarged pane starts at (416,736) and includes palm,
digits, facing and lining. Wrist stations coincide exactly but visual
continuity can still fail. Visible hand bounds are 59 × 44 versus
63 × 63 for the near grip. Investigate grouping and perspective
before changing scale. Other 62 windows and all 38 windows cover
right hair, cuff and arm. The neutral windows sample the removed
light, not evidence of missing limbs. Both lit readers still reported
stiff hair and simplified lap folds. The teacher does not supply
evidence for this exposed palm.

**Decision.** Preserve this as a contact study. For the imitation,
return the far hand behind the rising cloth and keep the elbow
direction legible up to disappearance. Resolve the missing sense
of a seated body through the pelvis, thigh and folded fabric as a
unit. Reserve a claim of bracing for a changed shoulder and trunk
over actual support in a controlled variant.

## Reproduce

From worktree root with a fresh destination:

```bash
i=docs/evidence/2026-12-26-plant
bash "$i/replay.sh" /tmp/plant
bash "$i/neutral.sh" /tmp/plant
```

The pose proof ran before the paired builds on the same source.
Each lit version passed 11 tests (plant 288.934 s, loose 284.349 s,
concurrent), repeated SVG and normalized report without the teacher,
two identical native checks and verified detail panes. The neutral
controls reuse those SVGs and had one check each.
