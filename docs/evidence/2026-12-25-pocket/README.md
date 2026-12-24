# The fold beside the wrist · 25 December

The [two colour families](../2026-12-25-laprise/README.md) put the
teal opening below the navy binding. At y820 the dark skirt begins
at x780 in roundpad, beyond the last facing sample at x779. At y830
it already begins at x763. Two distinct causes can delay its appearance.
Excess vertical drop can carry the lining down the thigh. Excess
sideways spread can carry the turn out over the wrist. Keep the
seam, wrist, apron, train, binding dye and lights.

## Resolve the fold first

Shortleaf takes up the extra drop quadratically between the low
loop and hip seam, ending at the narrow middle width. Drawleaf
squares the remaining sideways spread factor over the same interval.
Boundleaf combines them. The initial nine hip positions detected
self-crossings for each single change but none for the combination.
Adding intermediate poses exposed three failures in the combination.
No crossing studies went to visual review.

The adjacent cells on either side of row eight fold back over the
same projected corners near the hip. Splitting every quad in grid
order gives opposite diagonals on the two leaves. Even with ordered
depth at the corners, the two linear interpolants can cross inside.
Pair the diagonals in the projection while keeping the opposite
windings. Sharedfold tests only that change in roundpad.

Exact equality of projected corners is fragile. A decaying curl from
the knee still changes positions by less than a millionth of a unit
in part of this branch. Hipgrain instead pairs the material rows
from the low loop to the seam on the combined construction.
Where the projected triangles coincide, nonnegative depth differences
at their three corners imply nonnegative difference throughout by
linear interpolation. The remaining folds require intersection checks.

| Plate | Construction | Failed poses with old diagonals / 25 | F1 | Colour distance | Native PNG prefix |
|---|---|---:|---|---|---|
|1207|sharedfold|0|.324|35.4|227acb8226b9|
|1208|shortleaf|6|.324|35.4|89232544d6f8|
|1209|drawleaf|5|.330|35.3|28a4c802521d|
|1210|boundleaf|3|.330|35.3|ca188d5509f5|
|1211|hipgrain|3|.330|35.3|807de3f23f4d|

F1 and colour are breakage alarms. Negative controls use the same
vertices. Each rendered construction clears 81 hip samples for
transverse self-crossings on the high branch. In 25 hip positions
the facing clears itself, apron, train, arm and digits on the side
beyond the far belt anchor. No claim about unsampled poses.
The lower stripe and reverse remain visible in 15 knee and nine
hip positions. The 19 arm checks pass and the nine contact reports
match sharedfold. No hand fill or line changes in the SVG.

## At the hand

| Construction | Teal run at y820 | Main pale blue run at x750 |
|---|---|---|
| Teacher | 756–782 | 786–897 |
| Sharedfold | 780–795 | 775–883, 902–919 |
| Shortleaf | 764–795 | 772–883, 902–919 |
| Drawleaf | 780–795 | 773–916 |
| Boundleaf and hipgrain | 757–795 | 770–916 |

Both mechanisms matter. Reducing the drop opens the upper pocket.
Reducing spread keeps blue continuous at x750. At x730 hipgrain
retains blue from y785 to 860, compared with 801–870 in the teacher.
The exposed right boundary remains farther right. These are colour
runs after light and ink. In the uninked combination the facing ends
at x756 on y820 and the arm begins at x799. The hand does not move.

## Independent reads

All five report readers mentioned simplification in the figure and
clothing. Their three crops are identical. The first (0,768) is
cream and teal skirt, the second (896,512) hair and cuff, and the
third (320,960) light over skirt. The alleged neck and bow locations
in crops one and three cannot identify changes to the pocket.

In opposite orders at 2×, 1212 chose drawleaf for contact and 1213
shortleaf for the turn. The latter called it a cuff, outside the
window. Whole reader 1214 tied all four. 1215 weakly preferred
drawleaf and boundleaf. At native size 1218 and 1219 each chose
the first draft after the teacher and thought the other lost the
hand. In [780,880) × [835,910), roundpad and hipgrain differ by
one level in one channel of one pixel. The missing-hand explanation
fails. In the wider native crop both 1220 and 1221 preferred
hipgrain, though one again attributed it to fingers. Carry hipgrain
for the material construction and keep roundpad as whole control.
The wider windows include more than the area of change.

## Hipgrain whole check

Draft SHA-256 807de3f23f4d59ddd6863c4ba49c571c2bc6fd7826ada300295f5dbb2eb34496.
Two fresh readers saw the target, native draft, whole pair and
rubric. Both measured (127,204,191) at (100,420), x717 at ±20
and ±25, seated subject on the right, head above and coral shard
across the lower lap. Both identified all four subject tokens.

| Reader | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
|1216|4|4|4|2|4|3|
|1217|4|4|5|3|4|4|
|Mean|4|4|4.5|2.5|4|3.5|

1216 initially deducted for a less shy expression, then confirmed
the eyes were directed and engaged. Five figure checks counted
after confirming proportion. 1217 initially reported C4 D4 E3.
Reapplying the anchors to five intentional silhouette checks,
four feature checks and five overlap checks gave C5 D3 E4.
Neither reader saw a clear hand crossing the skirt or read the
hand shape well. 1216 also found the nose and mouth scratch-like
and wanted the waist and hand tied into a continuous lap. 1217
wanted less upright shoulders and a smaller, downturned head.
No contested axis. D and F miss four. Different readers from the
roundpad review, so these scores do not isolate a regression from
the fold. No whole approval, presentation or baseline change.

## Where the palm changes direction

The teacher has one pale run x790–827 at y830, 804–829 at y850,
832–846 at y880, and 847–850 at y900. Hipgrain starts at 796–825,
widens to 790–836, then breaks into four strips at y880. Light
can interrupt a run. At y850 the draft's left edge is the thumb.
The sharpest divergence begins before the fingers fan out. Test
the palm turning edge-on with the thumb tucked against its side
and the digits curling behind the edge. Preserve finger identities,
the cuff and contact by depth. Neither an added limb nor a hand
at the chest follows from the readers' guesses.

## Reproduction

Run `bash docs/evidence/2026-12-25-pocket/replay.sh "$(mktemp -d)"`
from the worktree root. Each build excludes image.jpg. Hipgrain's
independent rebuild repeats the SVG bytes and the manifest apart
from its output filename. The optional similarity check lacks
torch and open_clip in this interpreter.
Each new draft passed 11 tests and two identical native PNG checks.
