# Response · 28 December · R1c open

Would visibly changing the far arm and raising the knee help readers
recover the body's action as reliably as a smile? Preserve the planted
hand. Compare Fan to a tucked copy and the copy to an open response.
A recognisable expression alone would repeat [Acting](../2026-12-27-acting/README.md).

## Historical plates and reproduction

From root run `bash docs/evidence/2026-12-28-response/replay.sh .tmp/new-copy closed archive`
and repeat with a different unused directory and `open archive`. The archive
switch rebuilds the rejected plates, without the subsequent structural
correction. To reproduce the failure run verify.sh from this study with
the resulting plate directory. Omitting archive includes wrap.patch and
verification. The corrected mechanism has structural results only.

|ID|source|11 tests|F1 / distance|native SHA-256|
|---|---|---|---|---|
|56|Fan 27 reused|—|.433 / 27.4|f940d89faaf1c75c1e4b5902a8184549326cfd8f8c17f232006c26d6f101d8e4|
|37|Fan + Swivel + pose|244.487 s|.434 / 27.5|33dedcab1517789357bde800a6bfc3eb5918fc60708ea8dc95741a64e8140026|
|82|37 + open|256.400 s|.403 / 29.9|7fd6c83817d8e357dfc0548fbda7f3827a7b63db0cea4d385fe4743e2afc390d|

Parallel builds. Two teacher-free SVGs and two check images identical
within each new plate. **Both failed extended shoulder clearance.**
Keep the blinded observations as diagnostics only. No baseline change.

## What actually moved

Release the shoulders, lift the chin, open the eyes and lips with Acting's
response. Simultaneously lift the knee 0.30 head radii and release elbow
swivel from 75° to 0°. Nine samples. The far elbow moves from (589,645)
to (514,642), the planted wrist by 0.58. In the compiled SVG, routes.py
finds the far cuff at x591–617 vs 537–570 on row 575, exposed arm
x588–610 vs 526–554 on row 600. The far arm disappears at rows 723
and 732. Neither plate includes a visible central hand. At (665,675)
both have the near shirt panel. At x680, 37 has panel then belt at
690 and 720, 82 belt then mint fold. At y890 the four visible near
finger starts remain near 842,854,860,866. Report windows on 37 cover
the outer train gap, hair and iris. On 82 (480,800) is underskirt,
(672,928) teal train, and the train ends at x883 on row 960 in both.

The two isolated native readers saw opposite orders. Both saw the same
person, quiet vs smiling, and uncertain support. One identified the
newly exposed bent arm but found it awkward and inferred a hand there.
The other could not identify a clear change in body action. The smile
is legible. The cause and weight shift are not reliably conveyed.

## Scoring evidence

A saw 37/56/82 and B saw 56/37/82. Both located the upper-right seated
subject, pink angular lower shape and sample (127,204,191), x717 at both
tolerances. A initially gave skirt cloth then identified the pink zigzag
on neutral location follow-up. Both saw cream, blue, navy, teal, mint
and rose. A failed eye alignment, B hand readability. Both failed the
combined panel/hand crossing after separating the side fingers from
the supposed mitten on the blouse. A resolved tentative E6 and F5 to no,
wanted a more downturned head. B corrected B5 on 82 to yes and explicitly
failed F4 scale while keeping F3 placement. Its revised string transposed
the two, so use the named answers. A retained mid-frame detail, B did not.

Check disputed scale with ../2026-12-27-ensemble/landmarks.py on teacher
and native drafts. Local colour centroid distances, in frame units:

|image|eyes|near eye to bow|bow to cuff|cuff to wrist|
|---|---:|---:|---:|---:|
|teacher|95.8|225.6|221.4|220.2|
|56 and 37|92.6|223.6|221.6|220.2|
|82|95.5|229.9|221.2|219.7|

No common scale factor explains the impression. This does not settle
the relative masses of the head and clothes. Preserve the disagreement.

## Correction after the failed gate

The previous arm check only examined exposed skin against other parts.
The sloping sleeve surface crossed the yoke (12 triangle pairs at rest
in 37 and 13 in 82). Rolling the entire upper seam toward the viewer
also cut the neck. Using Fan's original outer puff plane cleared the
shirt but lost the fixed cuff offset. Instead seat the far joint behind
the chest by the combined puff and arm radii and turn the outer yoke
over the sleeve tangent before blending into the chest. The seam stays
attached. No visibility cuts.

The bias test also used a sufficient global bound for a rigid sash.
A yielding wing can recede locally. Keep that fast bound, then clip
only unresolved triangle pairs and require positive depth clearance at
every vertex of the overlap. With yielding disabled, 90° swivel and
48 lift, the negative control fails at −0.02739. Both corrected poses
pass the Fan verification suite, nine linked samples and the tucked
source passes the 36 swivel samples. This does not transfer any visual
verdict to the repaired source.

## Arbitration and next decision

C saw 82/56/37, calibrated on the seated subject, pink shard and both
x717 tips at the same RGB. C reported F4/5 but gave four true items,
which score 3. Use the observations. Run `.venv/bin/python scripts/portrait_scores.py
< docs/evidence/2026-12-28-response/checklists.txt`. F median 3.
All plates 4 / 5 / 4.5 / 3 / 4 / 3. All three reject the background
mass shapes. C specifically identifies angular simplification below
and on the right. All see the family of navy, blue, mint, cream and pink.

Keep Fan. Do not spend a formal review solely on the repaired cuff.
Study the teacher's large field boundaries around the seat and the
colour transitions where the arm, train, overlays and background meet.
Distinguish negative space from reflected light before changing the
composition. Test spontaneous support and gesture along with full likeness.
