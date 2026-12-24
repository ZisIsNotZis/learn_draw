# Does the hand carry the pose? · 24 December

Keep lashdepth as a study. None of these drawings passes the figure gate.
Test whether the bracing gesture depends on the elbow descending under the
puff, the hand turning edge-on, or both. If either is sufficient, expect
the arm to read as support without prompting and readers to distinguish
the corresponding pair in a comparison that excludes the face.

## Where the reading changes

Eight separate Luna contexts each saw just one unlabelled 1:1 crop.
Ask “请描述人物的姿势、朝向和重心，说明你依据的轮廓与遮挡，指出不能确定的地方。”
One per cell except two per image in b. Keep the same boxes for both.

|frame|reference|lashdepth|
|---|---|---|
|a head to belt|nearly upright, left three-quarter head|nearly upright, head closer to frontal|
|b including lap|both seated facing left, arm appears to brace, load uncertain|one coiled or floating tail, one possible seat or lean, hand hangs|
|c without head|seated or reclining with supporting arm|possibly seated, ambiguous skirt or tail, hand hangs|

The frames change more than arm visibility. A support reading survives
loss of the face. This does not identify a contact surface or measure force.

In the study the shirt runs from shoulder ends (670,470) and (860,445)
to waist centre (680,687), axis 20° left of down. Cuff corners clockwise
from upper left (852,592), (917,581), (927,625), (858,637).
The reference cuff slopes more steeply, roughly (835,610) to (910,582)
at the top. Hair hides the shoulder joint. The elbow (915,672) and wrist
(808,836) are construction stations. Compare exposed light runs below.
At the far support (197,766), x=195 changes from teal at y=760 to cream
at 780. Near (480,776) the reference goes pale to dark by 800. These
cloth turns do not locate either patella. The loaded hip (795,822) is
also inferred.

|row|reference|control|both|
|---|---|---|---|
|680|874–918|886–929|no qualifying run|
|730|841–899|847–895|845–893|
|830|791–827|796–826|796–826|
|850|805–830|792–836|801–832|

arm.py tests pale greenish sections at x=760…959. Shadows can remove
skin and fabric can qualify. The similar middle and wrist but spreading
palm motivated a second factor independent of the elbow.

## Construction and outcome

The upper arm swings from 25.7° to 12.3° right of down, projected length
57 to 65. Forearm shortens from 196 to 180 with the wrist fixed. The palm
half span drops from .86 to .57 arm radii. A thumb fixed in the wrist
frame crosses its own root (bracethumb and braceboth fail orientation,
no render). Derive its tangent from the palm's inside rail instead.
compare.py checks that elbow and hand changes commute on every part.
Changed footprints, exclusive upper bounds, are (776,627)–(937,838)
and (788,833)–(871,903). Only arm and hand family geometry changed.

|study|edge F1 / colour alarm|full resolution SHA256|
|---|---|---|
|lashdepth|0.286/45.7|dcdcf5522bbfe54f9201d653c5e38213120b6426d847ba48631a7ba6067f5524|
|bracearm|0.288/45.6|bbb04ffc6f9e99af83bb926c6c94f95cf3c097b349045a9629384a208b96c5ba|
|palmrail|0.287/45.6|4a6e3cad961552505d510e875194671641902fd5c7fb15bb7cdf9ad22689547c|
|bracerail|0.289/45.6|9a819082f0f516e706e7e1b24513031dd4ce80e50ad5951cea4e85a0ff0cf2dc|

Three independent five-image checks reject the long limb or small angular
hand, lost lap folds and extra lower rim. Head size reports conflict.
No head pixels changed. The crops at (832,448), (448,960), (640,960)
are outside the edits. The second is over skirt-teal before washes, the
third contains front, facing and teal. A reader's skin label for a warm
patch is unverified. Three further independent b reads described a seat
or possible lean, none volunteered a load on the hand. Two readers saw
paired body plates in control, palm, elbow, both order and its reverse.
Neither could rank them. Both inferred hip support. One also read the
reference arm as hanging here. These are context-sensitive observations,
not proof of equivalence. The paired crops match the originals byte for
byte after removing headers and gutter.

At x=680 from y=760 through 920, green below 190 marks dark crossings
at 770–771 in the reference and 766–767, 806–809, 853–858, 919–920
in control. Before line and wash, the facing wins at 796–863 and 908–929,
with skirt-front between. At x=450 and 750 there is blue in the reference
at y=800. Trace the hanging loop before removing any return. A crossing
can be a stroke inside a single visible sheet.

## Replay from the worktree root

Three suites passed 11 tests each in 213–218 s. Both cuff perturbations,
nine hip offsets, contact and sleeve clearance checked. Build without
reference, compare only after export. Use fresh neutral folders per read.

```bash
set -eu
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-gesture
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/gesture.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
"$py" -B "$w/frames.py" image.jpg "$r/reference"
"$py" -B "$w/arm.py" image.jpg
for v in lashdepth bracethumb braceboth bracearm palmrail bracerail; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  export PYTHONPATH=$x/$p:$x
  case "$v" in
    bracethumb|braceboth)
      if "$py" -B "$w/../2026-12-16-hand/proof.py" 2>"$x/failure"; then exit 1; fi
      grep "AssertionError: ('A-thumb'" "$x/failure"
      unset PYTHONPATH
      continue;;
  esac
  "$py" -B "$w/../2026-12-16-hand/proof.py"
  "$py" -B "$w/landmarks.py"
  "$py" -B "$w/banks.py"
  "$py" -B "$w/../2026-12-16-grasp/support.py" --strict
  "$py" -B "$w/../2026-12-24-grip/contact.py"
  "$py" -B "$w/../2026-12-24-sleevewind/clearance.py" --guide
  unset PYTHONPATH
  (
    cd "$x"
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p"
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  "$py" -B "$w/frames.py" "$x/check1/draft-fullres.png" "$x"
  "$py" -B "$w/arm.py" "$x/check1/draft-fullres.png"
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
done
PYTHONPATH=$r/lashdepth/$p:$r/lashdepth "$py" -B "$w/compare.py" "$r"/{lashdepth,bracearm,palmrail,bracerail}
```
