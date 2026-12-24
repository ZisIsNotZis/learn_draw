# What crosses the skirt?

Keep **prismturn** as a foreground study and **quillarc** as its control.
The extra light restores a separate green rise and a pink rim. No
consistent preference for the whole picture. The hand still reads
unclearly and the figure gate remains open.

## A local test of the blend

On the teacher's dark train take four patches away from contour ink.
The median RGB of each 7×7 neighbourhood is shown below. Reducing the
patches to 3×3 changes just one channel by one level.

| centre | sample | RGB |
|---|---|---|
| 812,945 | dark skirt | 41 87 112 |
| 836,945 | rose rim | 175 130 156 |
| 860,985 | green light | 104 223 162 |
| 833,985 | crossing | 204 235 184 |

For base B, rose R and green G, screening both contributions in display
RGB predicts 255 − (255 − R)(255 − G)/(255 − B) per channel. This gives
199 231 191. Clipped addition gives 238 255 206. The first is a better
description here. The samples come from slightly different locations
along gradients, so this cannot identify the original compositing method.
The renderer already uses screen. A missing crossing calls for examining
the paths first.

## Independent changes

| version | broad paths | rose rim | edge F1 / distance | PNG SHA256 prefix |
|---|---|---|---|---|
| quillarc | earlier | absent | .312 / 42.6 | 15fc3b196725 |
| prismrise | extended | absent | .314 / 41.3 | dd81edc40bfc |
| prismarc | earlier | present | .314 / 42.5 | 22d02bfb65e1 |
| prismboth | extended | present | .316 / 41.2 | 947dc9fa6f24 |
| prismturn | extended, new axes | present | .317 / 41.0 | 9cc04ea47cb2 |

Move the warm exit right and let a separate rounded green facet rise
from below the frame. The existing cyan return stays in place. At y=990
the warm bank now reaches x542. Green appears at x653–708, followed by
the cyan return from x806. The teacher has warm colour to x548 with a
break in its middle, green at x642–713 and another interval from x800.
The new warm shape still lacks that break. The second factor is a
tapered arc defined by its centre, radius and angular sweep. Its edge
crosses the cyan return independently of the hand. The two broad path
changes were tested together, so no separate preference follows for
either one.

In prismboth the lower warm bank stays pink. The chord between the
ends of each band carries its colour past the bottom of the picture.
In prismturn the amber gradient starts at the left turn and travels
toward the visible foot. The cool gradient follows height. Only two
gradient axes differ. At (482,992) the warm colour changes from
221 147 153 to 226 171 154, still less golden than 229 201 149.
The crossing is 209 238 218, still cooler than the teacher.
Do not infer a better pose from a closer hue.

## What readers saw

Two local readers saw the first four pairs in opposite orders. One
tentatively chose prismarc, the other quillarc. Both had difficulty
with hand contact. One reported a gap, another saw the green rise as
an extra point. A separate pair comparing prismturn and prismboth saw
little difference, one slightly preferring prismturn. The regular zigzag
still attracts attention. A reader of prismboth alone suggested a seated
or leaning pose and weight over the right hip, but could not locate a
support. The eyes read open and slightly startled. This single reading
does not establish the gesture.

Four full-bundle reviews still found broad locks, sparse folds and a
stiff or uncertain pose. For prismrise, prismboth and prismturn the
windows start at (960,576), (0,768), (512,832). The first covers hair
and cuff. The second covers train and cream fold despite reports of a
shoulder. The third covers skirt and lining. Prismarc also samples hair
and cuff, with skirt windows at (448,960) and (640,960).

## The apparent gap

At rest the palm covers 376.56 square drawing units of cloth. The
cloth covers 137.96 of the index. Both overlaps persist at nine hip
positions. There is no authored line along the near free edge of the
dark train. When probed as a complete edge, the arm and hand interrupt
it from (797,825) to (825,868). Removing the palm brings its return up
to (803,835). Removing the whole limb leaves it continuous from
(781,780) out of frame. Test that boundary as ink before changing grip.

Run `bash docs/evidence/2026-12-24-prism/review.sh` from the root.
The four new studies passed 11 tests each (159–203 seconds), with
matching double renders. The native pairs match the source crops.
The light boundaries pass the simple polygon check and stay fixed when
the lap moves. Removing the lights leaves identical canonical SVG.
