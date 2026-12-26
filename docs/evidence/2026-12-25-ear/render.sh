#!/usr/bin/env bash
# Build cheek controls and the eye variants sharing the unlined ear.
set -eu
unset PYTHONPATH
j=docs/evidence/2026-12-25-ear
d=docs/evidence/2026-12-16-return
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
py=$PWD/.venv/bin/python
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
mkdir -p "$1"
x=$(realpath "$1")/$2
airstudy=
case $2 in broadbank|windward|openair) airstudy=$2; set -- "$1" liftrim ;; esac
streamstudy=
case $2 in freerim|liftrim|earlyrim) streamstudy=$2; set -- "$1" drawknee ;; esac
windstudy=
case $2 in leetail|fanend|windjoin|gust|windbow) windstudy=$2; set -- "$1" drawknee ;; esac
kneestudy=
case $2 in drawknee|looseturn|kneesweep) kneestudy=$2; set -- "$1" boundhem ;; esac
hemstudy=
case $2 in gatherhem|doublehem|boundhem) hemstudy=$2; set -- "$1" lipbank ;; esac
bankstudy=
case $2 in lipbank|widefold|widebank) bankstudy=$2; set -- "$1" veillash ;; esac
tuckcurl=
if [[ $2 == tuckcurl ]]; then tuckcurl=1; set -- "$1" turnlash; fi
lashstudy=
case $2 in turnlash) lashstudy=1; set -- "$1" earspace ;; veillash) lashstudy=1; set -- "$1" archbone ;; esac
temple=
case $2 in archbone|earcurl|earspace) temple=$2; set -- "$1" forklight ;; esac
glint=
case $2 in lowlight|sidelight|lowrim|twolights) glint=$2; set -- "$1" forklight ;; esac
forklight=
if [[ $2 == forklight ]]; then forklight=1; set -- "$1" hipgrain; fi
rose=
case $2 in plunge|pinch|cascade) rose=$2; set -- "$1" hipgrain ;; esac
softgrip=
if [[ $2 == softgrip ]]; then softgrip=1; set -- "$1" thenar; fi
thenar=
if [[ $2 == thenar ]]; then thenar=1; set -- "$1" cuppalm; fi
palmstudy=
case $2 in rollpalm|foldthumb|cuppalm) palmstudy=$2; set -- "$1" hipgrain ;; esac
hipgrain=
if [[ $2 == hipgrain ]]; then hipgrain=1; set -- "$1" boundleaf; fi
pocket=
case $2 in sharedfold|shortleaf|drawleaf|boundleaf) pocket=$2; set -- "$1" roundpad ;; esac
laprise=
case $2 in kneeweave|hipweave|wrapweave) laprise=$2; set -- "$1" roundpad ;; esac
wriststudy=
case $2 in heel|roundpad|cupped) wriststudy=$2; set -- "$1" winglap ;; esac
cheekturn=
case $2 in bevel|drape|nestcurl) cheekturn=$2; set -- "$1" winglap ;; esac
headframe=
case $2 in azimuth|incline|oblique) headframe=$2; set -- "$1" winglap ;; esac
lapedge=
case $2 in earlylap) lapedge=1; set -- "$1" seaglass ;; winglap) lapedge=1; set -- "$1" waistwing ;; esac
farwing=
case $2 in waistwing|openfall|openwing) farwing=$2; set -- "$1" seaglass ;; esac
grasp=
case $2 in pair|noarc|pairplain|drawcloth|broadturn) grasp=$2; set -- "$1" seaglass ;; esac
inlet=
case $2 in inlet|highbank|highinlet|seaglass|blush) inlet=$2; set -- "$1" fore ;; esac
current=$2
case $current in drift|lagoon|ebb|underpool|overpool) set -- "$1" fore ;; esac
rim=
case $2 in pointed|bowed|wrap|limbus|wrapink|fore) rim=$2; set -- "$1" arch ;; esac
study=$2
bash "$d/replay.sh" "$x" softcoil --prepare-only >"$x.log"
# All cuff studies inherit the same seated figure.
variant=$2
case $variant in incline|settle|bothsoft|arch|tuckline|quietarch) variant=swing ;; esac
case $variant in fine|back|droop|sliver|hidden|fork|flaretip|whisper|pendant|crosscut|swing|gravity) set -- "$1" stitch ;; esac
case $2 in
  rim|shade|reach|bank|both|azure|azurewide|recede|saddle|tuck|flare|insert|crest|bias|spill|confluence|wedge|lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <"$j/ear.patch" ;;
  softcoil) ;;
  *) exit 1 ;;
esac
if [[ $2 != rim && $2 != softcoil ]]; then
  sed -i '/rows=.*ear rim against the rear hair/c\                 rows=())' "$x/$p/source/full/figure.py"
  grep -q 'near ear in the shadow' "$x/$p/source/full/figure.py"
  ! grep -q 'ear rim against' "$x/$p/source/full/figure.py"
fi
c=docs/evidence/2026-12-25-canthus
case $2 in azure|azurewide|recede|saddle|tuck|flare|insert|crest|bias|spill|confluence|wedge|lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <docs/evidence/2026-12-25-azure/azure.patch ;; esac
case $2 in reach|both|azurewide|recede|saddle|tuck|flare|insert|crest|bias|spill|confluence|wedge|lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <"$c/reach.patch" ;; esac
case $2 in bank|both) patch -p1 -d "$x" <"$c/bank.patch" ;; esac
case $2 in recede|saddle|tuck|flare|insert|crest|bias|spill|confluence|wedge|lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <docs/evidence/2026-12-25-azure/recede.patch ;; esac
case $2 in saddle|tuck|flare) patch -p1 -d "$x" <"docs/evidence/2026-12-25-hitch/$2.patch" ;; esac
case $2 in insert|crest|bias|spill|confluence|wedge|lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <docs/evidence/2026-12-25-rail/insert.patch ;; esac
case $2 in crest|bias|spill|confluence|wedge|lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <docs/evidence/2026-12-25-rail/crest.patch ;; esac
case $2 in bias|confluence) patch -p1 -d "$x" <docs/evidence/2026-12-25-bias/bias.patch ;; esac
case $2 in spill|confluence) patch -p1 -d "$x" <docs/evidence/2026-12-25-bias/spill.patch ;; esac
if [[ $2 == wedge ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-25-bias/wedge.patch; fi
b=docs/evidence/2026-12-25-border
case $2 in lipband|trainband|twobands|seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <"$b/base.patch" ;; esac
case $2 in lipband|twobands) patch -p1 -d "$x" <"$b/lip.patch" ;; esac
case $2 in seatband|pairedge|rewind|fall|stitch) patch -p1 -d "$x" <"$b/seat.patch" ;; esac
case $2 in trainband|twobands|pairedge|rewind|fall) patch -p1 -d "$x" <"$b/train.patch" ;; esac
u=docs/evidence/2026-12-25-unroll
case $2 in rewind|fall|stitch) patch -p1 -d "$x" <"$u/rewind.patch" ;; esac
case $2 in fall|stitch) patch -p1 -d "$x" <"$u/fall.patch" ;; esac
if [[ $2 == stitch ]]; then patch -p1 -d "$x" <"$u/stitch.patch"; fi
t=docs/evidence/2026-12-25-taper
case $variant in droop|sliver|hidden|fork|flaretip|whisper|pendant|crosscut|swing|gravity) patch -p1 -d "$x" <"$t/droop.patch" ;; esac
case $variant in fine) patch -p1 -d "$x" <"$t/fine.patch" ;; esac
if [[ $variant == sliver ]]; then patch -p1 -d "$x" <"$t/sliver.patch"; fi
case $variant in back|hidden) patch -p1 -d "$x" <"$t/back.patch" ;; esac
case $variant in pendant|crosscut|swing|gravity) patch -p1 -d "$x" <"docs/evidence/2026-12-25-tails/$variant.patch" ;; esac
case $study in incline|settle|bothsoft) patch -p1 -d "$x" <"docs/evidence/2026-12-25-lids/$study.patch" ;; esac
case $study in arch|tuckline|quietarch)
  for change in settle "$study"; do patch -p1 -d "$x" <"docs/evidence/2026-12-25-lids/$change.patch"; done ;;
esac
if [[ -n $rim ]]; then bash docs/evidence/2026-12-25-rim/apply.sh "$x" "$rim"; fi
case $current in drift|lagoon|ebb|underpool|overpool) patch -p1 -d "$x" <"docs/evidence/2026-12-25-current/$current.patch" ;; esac
if [[ -n $inlet ]]; then bash docs/evidence/2026-12-25-inlet/apply.sh "$x" "$inlet"; fi
graspdir=docs/evidence/2026-12-25-grasp
case $grasp in drawcloth|broadturn) patch -p1 -d "$x" <"$graspdir/$grasp.patch" ;; esac
case $grasp in pair|pairplain) patch -p1 -d "$x" <"$graspdir/pair.patch" ;; esac
case $grasp in noarc|pairplain) patch -p1 -d "$x" <"$graspdir/noarc.patch" ;; esac
wingdir=docs/evidence/2026-12-25-farwing
case $farwing in waistwing|openwing) patch -p1 -d "$x" <"$wingdir/wing.patch" ;; esac
case $farwing in openfall|openwing) patch -p1 -d "$x" <"$wingdir/open.patch" ;; esac
if [[ -n $lapedge ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-25-lapedge/fall.patch; fi
if [[ -n $headframe ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-25-headframe/$headframe.patch; fi
case $cheekturn in bevel|nestcurl) patch -p1 -d "$x" <docs/evidence/2026-12-25-cheekturn/bevel.patch ;; esac
case $cheekturn in drape|nestcurl) patch -p1 -d "$x" <docs/evidence/2026-12-25-cheekturn/drape.patch ;; esac
case $wriststudy in heel|cupped) patch -p1 -d "$x" <docs/evidence/2026-12-25-wrist/heel.patch ;; esac
case $wriststudy in roundpad|cupped) patch -p1 -d "$x" <docs/evidence/2026-12-25-wrist/roundpad.patch ;; esac
if [[ -n $laprise ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-25-laprise/weave.patch; fi
case $laprise in kneeweave|hipweave) patch -p1 -d "$x" <docs/evidence/2026-12-25-laprise/$laprise.patch ;; esac
pocketdir=docs/evidence/2026-12-25-pocket
if [[ -n $pocket ]]; then patch -p1 -d "$x" <"$pocketdir/match.patch"; fi
case $pocket in shortleaf|drawleaf|boundleaf) patch -p1 -d "$x" <"$pocketdir/$pocket.patch" ;; esac
if [[ -n $hipgrain ]]; then patch -p1 -d "$x" <"$pocketdir/grain.patch"; fi
case $palmstudy in rollpalm|cuppalm) patch -p1 -d "$x" <docs/evidence/2026-12-25-palm/rollpalm.patch ;; esac
case $palmstudy in foldthumb|cuppalm) patch -p1 -d "$x" <docs/evidence/2026-12-25-palm/foldthumb.patch ;; esac
if [[ -n $thenar ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-25-palm/thenar.patch; fi
if [[ -n $softgrip ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-25-palm/softgrip.patch; fi
if [[ -n $forklight ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-26-rose/forklight.patch; fi
case $temple in archbone|earspace) patch -p1 -d "$x" <docs/evidence/2026-12-26-temple/archbone.patch ;; esac
case $temple in earcurl|earspace) patch -p1 -d "$x" <docs/evidence/2026-12-26-temple/earcurl.patch ;; esac
if [[ -n $lashstudy ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-26-temple/turnlash.patch; fi
if [[ -n $tuckcurl ]]; then patch -p1 -d "$x" <docs/evidence/2026-12-26-temple/tuckcurl.patch; fi
case $bankstudy in lipbank|widebank) patch -p1 -d "$x" <docs/evidence/2026-12-26-bank/lipbank.patch ;; esac
case $bankstudy in widefold|widebank) patch -p1 -d "$x" <docs/evidence/2026-12-26-bank/widefold.patch ;; esac
if [[ -n $hemstudy ]]; then
  for hem in gatherhem doublehem boundhem; do
    patch -p1 -d "$x" <"docs/evidence/2026-12-26-turn/$hem.patch"
    if [[ $hem == "$hemstudy" ]]; then break; fi
  done
fi
if [[ -n $kneestudy ]]; then
  patch -p1 -d "$x" <docs/evidence/2026-12-26-knee/knee.patch
  case $kneestudy in
    drawknee) sed -i "s/crown, throat = .14, .08/crown, throat = .14, .05/" "$x/$p/source/full/figure.py" ;;
    looseturn) sed -i "s/crown, throat = .14, .08/crown, throat = .33, .08/" "$x/$p/source/full/figure.py" ;;
  esac
fi
case $windstudy in leetail|windjoin|gust|windbow) patch -p1 -d "$x" <docs/evidence/2026-12-26-wind/lee.patch ;; esac
case $windstudy in fanend|windjoin|gust) patch -p1 -d "$x" <docs/evidence/2026-12-26-wind/fan.patch ;; esac
case $windstudy in gust|windbow) patch -p1 -d "$x" <docs/evidence/2026-12-26-wind/gust.patch ;; esac
if [[ -n $streamstudy ]]; then
  patch -p1 -d "$x" <docs/evidence/2026-12-26-stream/stream.patch
  case $streamstudy in liftrim|earlyrim) patch -p1 -d "$x" <docs/evidence/2026-12-26-stream/lift.patch ;; esac
  if [[ $streamstudy == earlyrim ]]; then sed -i "s/launch = last$/launch = last-1/" "$x/$p/source/full/figure.py"; fi
fi
case $airstudy in broadbank|openair) patch -p1 -d "$x" <docs/evidence/2026-12-26-air/swell.patch ;; esac
case $airstudy in windward|openair) patch -p1 -d "$x" <docs/evidence/2026-12-26-air/swing.patch ;; esac
if [[ $glint == twolights ]]; then
  patch -p1 -d "$x" <docs/evidence/2026-12-26-glint/twolights.patch
elif [[ -n $glint ]]; then
  patch -p1 -d "$x" <docs/evidence/2026-12-26-glint/reflection.patch
  case $glint in
    lowlight) sed -i "s/below, offset = True, .16/below, offset = True, 0./" "$x/$p/source/full/figure.py" ;;
    sidelight) sed -i "s/below, offset = True, .16/below, offset = False, .16/" "$x/$p/source/full/figure.py" ;;
  esac
fi
if [[ -n $rose ]]; then
  patch -p1 -d "$x" <docs/evidence/2026-12-26-rose/exit.patch
  case $rose in
    pinch) sed -i "s/fall, gather = 1., 0./fall, gather = 0., .5/" "$x/$p/source/full/figure.py" ;;
    cascade) sed -i "s/fall, gather = 1., 0./fall, gather = 1., .5/" "$x/$p/source/full/figure.py" ;;
  esac
fi
w=docs/evidence/2026-12-25-fork
case $variant in fork|flaretip|whisper) patch -p1 -d "$x" <"$w/fork.patch" ;; esac
case $variant in flaretip|whisper) patch -p1 -d "$x" <"$w/$variant.patch" ;; esac
(
 cd "$x"
 test ! -e image.jpg
 "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" >build.log
)
(
 cd "$x"
 "$py" -B -m unittest discover -s "$p/tests" -t "$p" >tests.log 2>&1
) &
tests=$!
trap 'wait "$tests" || true' EXIT
for i in 1 2; do
  scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i" > "$x/check$i.log"
done
cmp "$x"/check{1,2}/draft-fullres.png
"$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 580,160,320,300 --zoom 2 -o "$x/05.png"
trap - EXIT
wait "$tests"
