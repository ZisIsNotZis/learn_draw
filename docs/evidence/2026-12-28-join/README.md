# Join · a light shared across the shoulder

After [Breeze](../2026-12-28-breeze/README.md), test whether grouping
planes by selective ink lets the eye follow the turn from shoulder to
elbow and from waist to lap. Use the open hand and seated pose of
[Return](../2026-12-28-return/README.md). Put the paired pale currents,
ink and receding blue bank of [Current](../2026-12-28-current/README.md)
behind it. Whole tried this bank with a different pose, hand and face.

## Falsifiable observations

Run openings.py on image.jpg and the native PNGs of Return, Current,
Whole, Breeze and Join. Four-connected pale regions can include several
objects. They test ink continuity, not material identity or readability.
The initial blue-biased sky test lost the whole warm right opening.
Instead accept light neutrals of either hue, vary channel spread and
remove narrow bridges with a five-pixel square. A question mark means
the seed itself missed. Bounds are x, y, width, height.

* The two right sky slots stay separate in all four earlier studies,
  as in the teacher. No reason here to move the outer hair.
* All six teacher probes join the near sleeve to the shirt, none
  of the four earlier drafts do. At y470 the teacher has no dark
  interruption from x775 to 834. Return inks the sleeve at x822–823.
  Let the pen lift toward the cap, preserving the underarm contact.
* Return and Breeze connect the shirt through the belt to the lap
  before erosion. The teacher joins shirt and belt but separates lap.
  Current and Whole already separate lap. Vary lower seam pressure
  across the pelvis without darkening the gathers.
* The pale pocket below the curl stops short of the left frame in
  the teacher even without erosion. Return, Current and Whole reach
  the frame. Bring the shaded return up under the curl. Keep both
  surfaces behind the hair, never cut either around the lock.

Use bash docs/evidence/2026-12-28-join/replay.sh NEW_DIR from root.
The probes run after the isolated build. No image informs the renderer.

## Outcomes

Native SHA-256 eba58d1bb30bc6ded2e32a2777c89c1c10218551c1549a588a40a8ab4d0beeef.
Edge F1 .445, colour distance 27.0. Two matching checks, 11 tests
in 183 s. The pressure validator previously looked up sheet marks
only, throwing a KeyError for the puff. Use the renderer's mark
enumeration and keep length and finiteness tests. Rechecked the
affected branch including all 27 head poses. The 27 field cases
and 18 bank cases ran on identical source before replay.

The puff joins in five of six probes. The pocket starts at x10–11
without erosion but reaches back to the upper curl, unlike the teacher.
The belt still joins the lap in all three unshrunk masks. The link
vanishes after erosion. That does not locate a gap in the belt seam.

The independent native reader saw a seated, pensive figure looking
down-left. The lap and contact were unclear, with bow tails merging
into blue and the centre stripe apparently clipped. Region origins
are (960,640), (896,512), (704,256). Run 2026-12-27-panel/ownership.py
on repeat.svg with the plate package on PYTHONPATH. All eight mesh
counts agree with compiled fills. The near panel overlaps belt at
354 samples, not the lower skirt. The hand and thumb cover train
at 110 and 422 samples. All 410 visible finger samples have no
other figure behind. This establishes projected overlap only.

## Single-draft review

A and B first sampled the composite (123/205/195). Use only the
corrected original calibrations. All three report 127/204/191, x717
twice, seated right and a pink angular lap overlay. Use final named
responses. A changed hand readability to yes and rejected E6 after
tracing both edges. The claimed fingers over navy are palm and thumb.
B confirmed B6 and F3–5 yes. C resolved C4 in favour of a traceable
source for the streamers. Both see related blue/navy, mint, cream and
pink, a more frontal expression, no panel crossing and simplified
mid-frame structure. Run scripts/portrait_scores.py with checklists.txt.

    A 4 4 3 4 4 3
    B 4 5 5 3 4 4
    C - - 5 - - -
    4 / 4.5 / 5 / 3.5 / 4 / 3.5

Do not promote. Eyes and hand geometry are unchanged from Return,
so the higher feature score than in Breeze's control is especially
weak evidence for improvement. The shoulder treatment is reusable.
