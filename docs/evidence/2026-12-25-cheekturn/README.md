# A cheek between two borders · 25 December

The [head windows](../2026-12-25-headframe/README.md) found longer
warm runs below the eye, despite similar widths higher up. Two
different constructions can shorten a run. A jaw turning earlier
takes the ear and neck with it. A lock falling across the cheek
interrupts skin but may leave a second strip visible on the other
side. Test them independently at the same pose, colour and line weight.

## Construction and prediction

Bevel raises the near jaw angle from .74 to .70 of cheek height
and carries it .43 instead of .33 of the way to the chin. Retain
the cheek tangent, chin, far cheek and ear construction. Drape bends
the free curl toward the chin by up to .12 of cheek-to-chin horizontal
reach. A squared sine has zero slope at both ends, preserving release
and tip. Nestcurl combines them. A first combined build stopped before
render because an insertion lacked patch context. The contextual patch
now locates the centre calculation after either jaw construction.

| Plate | Draft | PNG SHA-256 prefix | Edge F1 | Colour distance |
|---|---|---|---|---|
|1159|winglap|9d7c7f2ebea9f329|.324|35.4|
|1177|bevel|1f4c33f2eea64802|.323|35.4|
|1178|drape|622092da03512bc4|.322|35.4|
|1179|nestcurl|c7518271fd993b62|.322|35.5|

Last two columns are breakage alarms. The curl passes the nine-pose
orientation, boundary and depth checks in all three trials. Both jaw
constructions retain seven shared ear edges and six shared neck
edges, meeting at one point across 27 yaw, roll and nod combinations.
The eye rims, lip and nose checks pass at the drawn pose.

| Draft | First face interval ends at y325 | Face resumes after curl | First face interval ends at y345 |
|---|---:|---|---:|
|winglap|742|753–763|752|
|bevel|742|753–756|739|
|drape|733|744–763|745|
|nestcurl|733|744–756|739|

These are frontmost triangle samples from x650 before ink. At y325
the new curl shortens the central run by nine samples and exposes
nine on its other bank. At y345 it can only interrupt the wider jaw.
A shorter central run alone gives no evidence for a smaller head.

## Independent comparisons

All three report readers called out heavy hair and sparse clothing
folds. Bevel and drape were called small, nestcurl large. None moved
the skull. All three report crops are byte-identical across all four
drafts. The supposed shoulder in the first crop is the skirt edge
(0,768). The second covers hair and cuff (896,512), the third rose
light over skirt (320,960). Only the second supports a shoulder-area claim.

In opposite orders on the enlarged pairs, 1180 tied winglap, drape
and nestcurl ahead of bevel, 1181 chose winglap for the transition
into the neck. Both whole readers 1182 and 1183 tied all four.
Retain winglap. Pause changes to face size and side hair.

## Whole review of winglap

Two new readers received target.jpg (identical to image.jpg),
draft-fullres.png and side-by-side.png, in that order, plus the
six anchors in 2_GOAL. Draft SHA-256
9d7c7f2ebea9f329192a9a81950461cef6c022c44579c4133ce78566ef758a0b.
Both measured RGB 127,204,191 at (100,420) and rightmost x717 for
both tolerances, placed the seated character on the right with head
upper right, and located the lower pink streamer near x220–420,
y780 to the bottom. Both first named the navy lap. The streamer
locations were requested separately to check the lower shape.

| Reader | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
|1184 after recheck|4|5|4|4|5|4|
|1185|4|4|4|3|4|4|
|Mean|4|4.5|4|3.5|4.5|4|

1184 initially gave 4/3/3/4/5/3. Five reported B items were
inconsistent with 3. Asked to reconcile counts and locate the
supposed extra leg, the reader traced it to the sleeve and hand,
withdrew the limb objection and revised B and C. Five composition
items and a simplified field gave F4 on recount. The reader now
prioritises the more forward gaze and recommends lowering it.
1185 found a large head, angular hand and unclear skirt crossing,
prioritising a broader seated silhouette and clearer hand contact.
Both saw all identity tokens, connected masses and simplified
composition. The feature axis misses four. No contested axis,
no promotion or presentation.

The physical arm explanation is consistent with the frontmost
triangles. At y620 cuff spans x852–916 before a strand. At y675
the arm is x885–928, at y750 x832–878, at y825 x797–830. At y850
the palm follows the thumb, x800–837. At y875 skirt reappears
between thumb and fingers. At y900 only a fingertip remains on the
right edge. At y975 and 1023 the opaque right boundary is teal
skirt. These stations locate the parts. They do not prove that
the small hand silhouette communicates the contact.

[Earlier controls](../2026-12-25-grasp/README.md) changed finger
spacing, the rose arc and the cloth edge. Before another edit,
test whether the wrist turn, thumb opposition and contact are
legible separately in a hand crop, then with the whole forearm.
A missed wrist turn could unify the two different first impressions.
Do not infer a missing limb or rotate the whole body from these reads.

## Replay

From the worktree root run
`bash docs/evidence/2026-12-25-cheekturn/replay.sh "$(mktemp -d)"`.
The replay regenerates review plates and checks source pixels,
attachments, visibility and sample facts. Visual judgements are
recorded above and require fresh readers to repeat.
