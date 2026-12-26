# Which way is the lean? · 26 December 2026

The [last panel](../2026-12-26-canthus/README.md) disagreed on whether
the body stood upright or curled up. Use the visible clothing landmarks
before rotating the whole figure. On the teacher the far cap rolls
out near (635,435), the hair covers the near seat around (850,440),
the blouse meets the belt near (675,682) and the lower belt dips to
about y730. These are approximate visual readings. The shoulder joints,
spine and pelvic axis are not visible. A line between the shoulder
midpoint and upper belt projects roughly 15–17° off vertical. A change
of ten units in a landmark can move that estimate by several degrees.

## Paired drawing decisions

65 is [poise](../2026-12-26-poise/README.md) 46. Its shoulder midpoint
already projects considerably to the right of its belt. Its far cap is
low and tucked inside. In 94 open and raise this seat with chest turn,
let the cuff hang towards the far belt end, recut the puff and carry
the opening along the rebalanced shirt. Leaving the old placket in
place split the exposed stroke under the bow at 30°. In 32 also pull
the upper belt taut and gather broader, higher fronts from below the
bow. The lower round and the skirt attachment stay pinned. This tests
two grouped changes, not individual parameters.

| plate | far seat | upper belt centre | horizontal offset | projected angle |
| --- | --- | --- | ---: | ---: |
| 65 | 671,470 | 680,688 | 86 | 20.5° |
| 94 | 640,444 | 680,688 | 70 | 16.1° |
| 32 | 640,444 | 680,672 | 70 | 17.2° |

Shared near seat (861,445), lower belt (680,730), skirt attachment
centre (680,712), wrist (808,836). The taut rim is an intentionally
strong contrast. The question is whether the opening reads as cloth
and the seat as relaxed without sacrificing an attached arm.

## Checks

From worktree root run `bash docs/evidence/2026-12-26-rake/replay.sh /tmp/rake`
with a fresh path. Use poise/compare.py on the three artwork.svg files
in order 65,94,32. Pipe checklists.txt through scripts/portrait_scores.py.
Preflight used identical figure sources. Both versions clear the shirt
and far arm through 26–36° with a continuous exposed placket. At 26,
31 and 36° both fronts share the actual seam, clear the figure and
hang in front of the belt. Each isolated replay checks the manifest,
SVG, normalized report, two native renders and detail panes.

| plate | 11 tests | edge F1 | colour distance | native SHA256 prefix |
| --- | ---: | ---: | ---: | --- |
| 65 reused | — | .347 | 33.6 | a328ee645cf1 |
| 94 | 262.308 s | .342 | 33.6 | a1b5cc3085e3 |
| 32 | 261.279 s | .346 | 33.6 | eb09453a3293 |

All 14 compared hand, digit and skirt paths stayed identical. At
y=440 the new far sleeve occupies x=609–639 where 65 has no sleeve.
At y=530 its visible width grows from 6 to 26. The far arm on both
new plates spans x=587–614 and y=602–706. On 32 the two fronts
start at y=585–588 instead of 624–626, with the far one reaching
x=615. The palm remains at x=794–854, y=834–876. Check the sleeve
and locks at (896,512), near eye at (704,256), far eye at (576,256).

## Independent readings

Both readers located the seated subject and pink shard and returned
127/204/191 and x=717 twice. Orders 32/65/94 and 94/65/32. Every
plate received 4/5/4/4/4/3 and 4/5/4/4/4/2. No contested axis.
Neither saw the intended expression or chest crossing. A preferred
32 and 94 slightly over 65 for pose. B marginally preferred 94.

Both placed a hand at (682,685) or (675,695) as well as fingers at
(850,885). The central placement cannot belong to the far arm.
Both also described a hand below the bow in the teacher, consistent
with [drape](../2026-12-26-drape/README.md). Preserve the responses
but do not treat B2 or C3 as proof of a correctly traced limb. The
same control scored 5 on style in the previous panel versus 2.5
here. Compare within panels. No improvement on any counted item.

32 alone read as riding a broom with a hidden arm. 94 alone read as
hunched towards a light. There is no broom in the drawing. Both
single readers reported heavy locks, sparse lashes and weak layering.
Retain 94 as a shoulder study. No basis for the added tension of 32
or for another global rotation. No promotion.

## A different constraint

Run 2026-12-24-rest/features.py on image.jpg. Across four cutoffs,
the teacher nose mark stays near (660,318) and lip near (682,353).
In the shared head, nose_mark spans x645–647 at y322–326 and the
mouth spans x661–669 at y358–360. Chin (678,384) versus approximately
(690,379) on the teacher. The marks all move left and down, despite
one reader placing the face to the right. Test the whole facial frame
relative to the hat, fringe and neck, retaining local eye construction
as a control. A common displacement is a hypothesis, not a direction
to translate individual marks. Check the far lock and layered upper
lash separately from lower-face placement.
