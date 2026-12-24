# What shows through the hair?

Keep **windeye** for the opening between the rear locks and **tailwind**
as control. The change is local. The figure still lacks a clear seated
read. No baseline change.

## Two different ways to expose the shoulder

In tailwind the light side of the rear fall is a single surface. The
outer edge moves from (911,364) past (953,494) to (986,578). The strand
over the cuff branches from the shaded side at row 6. Widening that
strand would cover still more of the sleeve.

* **windeye** splits the lit surface along its length. From row 8 to
  row 18 the two strands separate and then meet. The fine outer strand
  narrows as the space between them opens. The two new ink lines trace
  free boundaries. Both continue through any occlusion.
* **leeveil** lets the rear fall hang closer to the shoulder after the
  branch. The first smoke test at constant depth found two transverse
  crossings of the lining and shaded hair at 31°. The hanging length
  now recedes behind the lining. This changes depth as well as silhouette.
* **leeeye** combines the two. At station 13 both openings span 36.85
  units along the material row. Only windeye exposes the field at its
  midpoint. In leeeye the front strand covers it.

The other triangles, including the front lock, have identical hashes
(47c2ac57ea1e). At every integer turn from 26° to 36° the three new
studies passed the upper-body transverse crossing and front-strand
coplanar area checks. The outer arm mark has one visible run throughout.
The strand covers 116.59 square units of cuff at 31° and none of the
arm or palm. Minimum tested pen clearance from the arm is 3.28.
These checks do not prove safety at arbitrary angles.

## Read the opening from top to bottom

| height | reference neutral interior | windeye field | leeeye field |
|---|---|---|---|
| 465 | 913–931 | 907–938 | 907–915 |
| 505 | 919–936 | 921–952 | 910–921 |
| 535 | 925–932 | 946–960 | 910–927 |
| 545 | no clear outer run | 955–963 | 912–931 |
| 565 | no clear outer run | 971–972 | 932–939 |

The teacher column uses a channel spread below 16 with all channels
above 190, at least four consecutive pixels. Increasing the spread
limit to 26 moves the first three outer runs by at most one unit per
edge. The cream sleeve also qualifies, so check the interval against
the original shoulder before identifying it. At 545 the light interval
885–911 is on the sleeve side. Absence of a run does not prove closure.
The other columns count integer positions with no figure or hat triangle
between the new edges, before ink. They describe direction and taper,
not subpixel matches. The lower end in windeye runs too far out. Moving
the entire fall inward hides the upper opening behind the front strand
and sleeve while leaving the lower opening broad.

## Independent observations

Two readers compared identical pairs in opposite orders. One grouped
tailwind, leeveil and windeye ahead of leeeye, finding a distracting
diagonal in the latter. The other grouped windeye and leeveil first,
then leeeye and tailwind. Both still saw broad hair. Neither established
a preference between windeye and leeveil. Retain the former because
it exposes the field between separate locks without moving the shoulder
overlap. The claimed shorter front tail in leeeye is inconsistent with
its unchanged geometry and visible edge runs.

The three full-bundle readers saw broad locks, simplified clothing and
an uncertain pose. A separate reader of windeye alone identified the
hand near the skirt, a nearly frontal face and possible surprise. They
could not distinguish sitting, standing or floating. The windows starting
at (448,960) and (640,960) cover skirt surfaces, despite a reported
hat brim. Windeye also samples hair, cuff and arm at (960,576).
Both hanging versions sample cream fold and train at (0,768).

| version | edge F1 | colour distance | PNG SHA256 prefix |
|---|---:|---:|---|
| tailwind | .308 | 42.9 | 6d076ab28ed5 |
| windeye | .312 | 42.6 | 3660e1d21522 |
| leeveil | .310 | 41.8 | 56ce40944951 |
| leeeye | .314 | 42.0 | 11fbe7797aaa |

Run `bash docs/evidence/2026-12-24-hairbanks/review.sh` from the root.
Each new study passed 11 tests (195–202 seconds) and produced matching
paired renders. The script checks the 2× plates against both originals.
The reference remains outside the isolated builds.
