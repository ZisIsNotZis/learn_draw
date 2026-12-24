# What narrows the opening below the sleeve? · 25 December

The [colour scan](../2026-12-25-current/README.md) grouped cool
materials. Recheck the earlier [elbow study](../2026-12-25-elbow/README.md)
on fore. At y650 the teacher has dark strokes around x775–781, 832,
848–873 and 879. The first two bracket a blue rise. In fore, at
y650.5 the bodice ends at x770, blue occupies only x793–795 and
skin begins at 881. At y640.5 the cuff lining starts at 858. By
y650.5 it has already disappeared. Two issues coincide here: the blue
rise barely reaches the row and the dark sleeve ends above it.

## Separate colour from silhouette

Use the curl rise (trough minus crest height) as the scale for the
blue bank. Lift its crest from 1.88 to two rises above the hip,
leaving the throat and the tangent controls relative to the crest.
This tests whether revealing a rounded blue peak alone closes the
apparent gap. It cannot replace the missing dark sleeve. The lift
may also change the field beyond the elbow, so check the entire frame.

Cross that lift with the tilted two-stop wash and the green return
in front of the pale eddy. The return lies outside the elbow crop.
There the only second variable is the wash. Whole reads cannot split
the two contributions. The [earlier sash](../2026-12-24-sash/README.md)
remains a competing explanation for the blue shape and inner line.

A smoke check caught reversed layer order when a line-number insertion
followed the longer wash definition. Apply the return before the wash.
Check order in the compiled SVG too. No misordered study was rendered.

|Frame|Crest|Wash and return|F1|Distance|
|---|---|---|---|---|
|1127 fore|low|original|.330|38.3|
|1134 inlet|low|combined|.324|35.7|
|1135 highbank|high|original|.330|38.3|
|1136 highinlet|high|combined|.324|35.7|

In both pairs substituting the compiled bank path reproduces the
other SVG byte for byte. Its changes span [529,1016) × [639,947).
At y650.5 the higher bank fills x770–831, ending near the teacher's
outer dark stroke. At y640.5 it is already visible at x774–807,
above the reference turn near y646. The arm still begins at x881 on
the first row. No dark interval separates the two cool colours.

Three fresh check reads described a stiff or exposed arm, simplified
folds and hair and an edge under or across pink. Windows with margins
begin at (0,736) on cream and teal skirt, then (864,480) on hair and
cuff for 34/36 or (896,672) on hair and arm for 35, then (288,896)
on the knee valley under rose light. No shoulder in the first or bow
in the third.

At 2× (34/35/27/36 and reverse), one reader paired the tilted washes
for cooler colour, attributing the difference to a light patch.
The light paths are identical. The other weakly preferred highbank.
Whole 35/36/34/27 and reverse both tied for gesture and composition.
Keep the lower crest. Use inlet as a colour study only. The evidence
does not settle the identity of the rounded blue shape.

## Cool light and a warm hand

The first local read raised a separate concern about peach skin.
At (890,680), (850,740) and (820,800) the teacher has a cool pale
forearm. Near (870,920) the colour is mauve. This does not prove
that the whole pink shape belongs to a finger. Earlier solid pink
digits sometimes read as a shoe. Preserve the sleeve shadow and
compare a common cool dye from elbow to fingertips with a progressive
change across the hand, keeping the neutral face and far arm fixed.
Place the start below the lowest wrist vertex, the intermediate stop
at the middle knuckle and the end at the lowest fingertip. Use the
same field for thumb, palm and all fingers, avoiding a colour break
at the knuckles.

|Frame|Exposed skin|F1|Distance|
|---|---|---|---|
|1134 inlet|warm|.324|35.7|
|1137 seaglass|cool|.325|35.5|
|1138 blush|cool to rose|.325|35.5|

The wrist and all four knuckle seams coincide in nine combinations
of yaw (26°, 31°, 36°) and vertical hip offsets (−8, 0, 8).
The native wash runs from y837.1 to 908.5, with its turn at 52.8%.
All path geometry and ink match. Changed pixels between the last
two live inside [788,870) × [834,902). Both new check reads still
flag simplified drape, hair and overlap. Same windows as inlet.

The two 2× readers (38/34/37 and reverse) both rejected the peach
cast. They chose opposite cool versions for differences attributed
to the forearm, which is identical there. One saw a small hand, one
too much exposed hand. Whole 34/37/38 and reverse tied. Keep seaglass
for the common cool colour. No evidence for changing the finger hue
or promoting a new composition.

### Do not extend the fingers to the pink arc

A teacher-only reader at 2× placed the pale tip near (258,615) in
the crop, roughly (859,918) in the frame. They described a triangular
patch and a second band. A full-then-crop reader also found the small
patch ambiguous. Scan the teacher in x760–959 from y830 down. At
three RGB tolerances around the pink interior, the large connected
component begins at y919, 915 and 915. At tolerance 35 two small
islands above it end by y909. In the SVG the [rose return](../2026-12-24-prism/README.md)
already begins at y916, spans x831–851 at y940 and continues under
the mint light near the frame edge. This supports a separate arc.
Colour connectivity alone cannot establish what the smaller patch is.
Do not use the lower arc as a landmark for finger length.

## Reproduce

Run in Bash from the worktree. Each new build runs in a tree without
the teacher. Two draw checks must agree byte for byte on the full PNG.
The native comparison panels are verified against their source crops.

```sh
e=docs/evidence/2026-12-25-inlet
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
r=$(mktemp -d)
py=$PWD/.venv/bin/python
for v in fore inlet highbank highinlet seaglass blush; do
    bash docs/evidence/2026-12-25-ear/render.sh "$r" "$v" || exit 1
done
bash "$e/pairs.sh" "$r" "$r/plates"
bash "$e/hands.sh" "$r" "$r/plates"
"$py" -B "$e/verify.py" "$r" "$r/plates"
"$py" -B "$e/span.py" "$r"/{fore,highbank,seaglass}/"$p/artwork.svg"
"$py" -B docs/evidence/2026-12-25-elbow/banks.py "$r/fore/$p/artwork.svg"
PYTHONPATH="$r/blush/$p:$r/blush" "$py" -B "$e/hand.py" "$r" "$r/plates"
"$py" -B "$e/arc.py" "$r/blush/$p/artwork.svg"
```

## Reading seaglass at native scale

Both draft-only readers described sitting from the spread of the
skirt. One suggested a staff, the other possible magic. Neither
could establish the contact. There is no staff in the object model.
The arm and hand meet the skirt, and the rose arc starts below the
visible fingertips. Do not treat guessed props as missing objects.

All five new frames passed 11 tests apiece (174–193 seconds per
suite) and repeated full PNGs. The optional similarity run on 1137
was unavailable. The environment lacks open_clip and torch.

The first two independent rubric reads (A–F) were 3/4/4/4/5/4
and 4/4/4/3/5/4. The first named identity (upright pose and gaze),
the second lower-body craft (far arm, lap and hand clarity). The first
had deducted for a less shy expression without reporting a blank face,
and listed six B hits for four points. Asked to check A and B, they
revised to 5/5/4/5/5/4, allowing 4 for stricter framing. The spontaneous
D change and reversal on pose undermine that high reading. The second
saw a faint nose and partly legible hand. Check D independently.

The far sleeve, cuff and arm occupy about 1431, 178 and 1602 square
units of clipped fill respectively, measured at row centres. Cuff
rows 595–610 meet arm rows 608–700. The latter tapers out at the
lap. Presence in the SVG does not establish recognition.

The additional reading gave D4 (all items, faint nose, expression
short of the target). All three preliminary rubric attempts above
are **void for the gate**. I omitted the required first-output sight
test and side-by-side panel. Keep the observations only. Two new
readers received the full protocol and no previous judgements.

Both r1139 readers correctly gave the sampled RGB, x717 for ±25,
right-sided seating and the skirt with pink crossing. Neither stated
the ±20 result. Keep their feedback on framing and the angular hand
outside the counted pair. Repeat with explicit separate reporting.
Bundle 1137 full PNG SHA-256
`362b7d051d1a2e911d805c4c2e04a8b19afef9b0d77cc02dd22e01aeda3a26cc`.

### Counted native review

Both reported RGB 127/204/191, (717,383) at ±20 and ±25, seated
right, head high and jagged pink across the lower dark lap. The
sample component used by r1140 is the largest in both cases (labels
3 and 10 respectively). Both saw native draft, teacher and paired view.

|Reader|A|B|C|D|E|F|Biggest defect and proposed change|
|---|---|---|---|---|---|---|---|
|r1140|4|4|5|3|4|3|Identity, apparent extra limb. Clarify the hand ending on the skirt.|
|r1141|4|5|4|4|4|4|Identity, alert expression and loose framing. Enlarge and lower the lap.|
|Mean|4|4.5|4.5|3.5|4|3.5|Below D and F targets, identity concerns remain.|

Both missed the hand/panel crossing over the skirt edge. The first
saw a limb-like continuation, the second no phantom limb. The rose
return continues below the hand, but the reader did not locate the
offending shape precisely. Test the contact by separating the visible
finger group from the nearby light in independent comparisons. Keep
wrist attachment fixed. Do not lengthen the fingers, invent a prop
or rescale the whole figure on that evidence. No baseline change.
