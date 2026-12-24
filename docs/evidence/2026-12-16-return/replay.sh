#!/usr/bin/env bash
# Build the covered figure, including every earlier attachment correction.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../.."
py=$PWD/.venv/bin/python
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
mkdir "$1"
out=$(cd "$1" && pwd)
git archive 84b1136f scripts "$p/source" "$p/tests" | tar xf - -C "$out"
skirt=$here/../2026-12-16-long-skirt
tie=$here/../2026-12-16-ribbon
hat=$here/../2026-12-16-hat
for edit in "$skirt/covered.patch" "$skirt/return.patch" "$tie/tie.patch" "$hat/hat.patch" "$hat/fan.patch" "$here/../2026-12-16-gaze/gaze.patch" "$here/../2026-12-16-locks/locks.patch" "$here/../2026-12-16-hand/behind.patch" "$here/../2026-12-16-hand/turn.patch" "$here/../2026-12-16-field/swell.patch" "$here/../2026-12-16-field/curl.patch" "$here/../2026-12-16-throat/throat.patch" "$here/../2026-12-16-throat/tones.patch"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
cp "$tie/ribbon.py" "$hat/hat.py" "$out/$p/source/full/"
for edit in "$here/../2026-12-16-knot/crease.patch" "$here/../2026-12-16-knot/cinch.patch" "$here/../2026-12-16-shoulder/shoulder.patch" "$here/../2026-12-16-wind/gust.patch" "$here/../2026-12-16-wind/sweep.patch" "$here/../2026-12-16-wind/dome.patch" "$here/../2026-12-16-gesture/gesture.patch" "$here/../2026-12-16-gesture/placket.patch" "$here/../2026-12-16-gesture/profile.patch" "$here/fold.patch"; do
    patch --batch --fuzz=0 -d "$out" -p1 < "$edit"
done
# The main sequence follows the cloth and face studies. The depth and
# tone controls stop after a single change to their respective parent.
target=${2:-fold}
# Keep the independent line controls separate from their combined descendants.
both=(edging/binding edging/creaseweight)
through_swing=(gathers/inset gathers/banks gathers/wrapbelt blousing/pool blousing/glide blousing/turnedge rib/rib rib/sternum lean/lean lean/swing)
folds=("${through_swing[@]}" sash/sash sash/hollow)
later=()
case "$target" in
    rest) stop=axis ;;
    shade) stop=train ;;
    prism) stop=fan ;;
    shadeonly) stop=release ;;
    regard) stop=lower ;;
    slim) stop=flow ;;
    flight) stop=slim ;;
    binding|creaseweight) stop=liningwidth; later=("edging/$target") ;;
    balance) stop=liningwidth; later=("${both[@]}") ;;
    aperture|canthus|meridian|hinge|nod|nodaxis|cleft|ringlet|earseat|nape|yoke|dropwing|lapel|anchored|sailor|boundwing|rollarc|lowroll|turnsilk|bluefold|notch|sweepcuff|elbow|cuffshade|slip|drapehand|foldshade|cufflip|frontaxis|laploop|hang|bearing|kneepin|kneepull|kneeseat|kneelock|kneespan|loft|seatloft|threadseat|quiet|braid|wrap|quietwrap|zig|zigwrap|hipfork|coolbank|foldbank|leeward|backsweep|longarc|gust|cuffguide|gripfront|gripcurl|gripskin|templefold|templelight|earloop|earlift|browfan|browrose|browboth|twinaxis|twinnod|pairlevel|pairnod|pairmark|pairiris|pairroll|lidrise|lidtilt|lidcrest|lidarc|irisbank|irisvault|lidrest|lashfan|lashpair|lashdepth|freegrain|hiprest|hanggrain|hangrest|carryloop|hitchloop|bridgefold|bridgehitch|kneefan|hipfan|twinfan|fanfacing|fantip|fanboth|trainarch|trainroll|trainarc|turnseat|droppedcollar|windbank|dressed|tailwind|edgecurl|windcurl|forkink|pleatpull|pleatink|leeveil|windeye|leeeye|wavearc|wavebody|waveboth|quillarc|prismrise|prismarc|prismboth|prismturn|sidedark|sideglow|gripdent|gripedge|lipseat|lipline|lipboth|tipplane|tipink|tipboth|farpuff|pinroll|puffroll|outerpuff|outerroll|bluecrest|rosebank|crestbank|foamtip|tideline|foamtide|sprayroot|tideroot|kneerise|apronreach|thighturn|spreadseat|fanseat|lapdip|kneeroll|saddleroll|jawturn|orbitlift|sightline|downlook|browseat|lowpupil|lowregard|templerise|templegaze|glideiris|vaultiris|socketglide|socketvault|socketstill|glintseat|bankfront|dartfront|sidebend|sidepull|plumbarm|turnarm|deepreturn|freehang|kneeward|hipward|swingback|stayarm|lappleat|lapink|openloop|rollloop|shortloop|petalloop|rayturn|early|highpart|litpart|bothpart|vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil|lipweave|deepweave|bracearm|bracethumb|braceboth|palmrail|bracerail)
        stop=liningwidth
        later=("${both[@]}" "${through_swing[@]}")
        for edit in orbit/aperture orbit/canthus orbit/meridian orbit/hinge pitch/nod; do
            later+=("$edit")
            if [[ ${edit#*/} == "$target" ]]; then break; fi
        done
        case "$target" in
            nodaxis) later+=(pitch/axis) ;;
            cleft) later+=(pitch/cleft) ;;
            ringlet) later+=(pitch/cleft ringlet/ringlet) ;;
            earseat) later+=(pitch/cleft ringlet/ringlet ringlet/earseat) ;;
            nape) later+=(pitch/cleft ringlet/ringlet nape/nape) ;;
            yoke) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke) ;;
            dropwing) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing) ;;
            lapel) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/lapel) ;;
            anchored) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/lapel wings/anchored) ;;
            sailor) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor) ;;
            boundwing) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing) ;;
            rollarc) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc) ;;
            turnsilk) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk) ;;
            bluefold) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold) ;;
            notch) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch) ;;
            sweepcuff) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff) ;;
            elbow) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff tips/elbow) ;;
            cuffshade) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff tips/elbow tips/cuffshade) ;;
            slip) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff tips/elbow tips/cuffshade palm/slip) ;;
            drapehand) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff tips/elbow tips/cuffshade palm/slip palm/drapehand) ;;
            foldshade) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff tips/elbow tips/cuffshade palm/slip palm/drapehand palm/foldshade) ;;
            cufflip|frontaxis|laploop|hang|bearing|kneepin|kneepull|kneeseat|kneelock|kneespan|loft|seatloft|threadseat|quiet|braid|wrap|quietwrap|zig|zigwrap|hipfork|coolbank|foldbank|leeward|backsweep|longarc|gust|cuffguide|gripfront|gripcurl|gripskin|templefold|templelight|earloop|earlift|browfan|browrose|browboth|twinaxis|twinnod|pairlevel|pairnod|pairmark|pairiris|pairroll|lidrise|lidtilt|lidcrest|lidarc|irisbank|irisvault|lidrest|lashfan|lashpair|lashdepth|freegrain|hiprest|hanggrain|hangrest|carryloop|hitchloop|bridgefold|bridgehitch|kneefan|hipfan|twinfan|fanfacing|fantip|fanboth|trainarch|trainroll|trainarc|turnseat|droppedcollar|windbank|dressed|tailwind|edgecurl|windcurl|forkink|pleatpull|pleatink|leeveil|windeye|leeeye|wavearc|wavebody|waveboth|quillarc|prismrise|prismarc|prismboth|prismturn|sidedark|sideglow|gripdent|gripedge|lipseat|lipline|lipboth|tipplane|tipink|tipboth|farpuff|pinroll|puffroll|outerpuff|outerroll|bluecrest|rosebank|crestbank|foamtip|tideline|foamtide|sprayroot|tideroot|kneerise|apronreach|thighturn|spreadseat|fanseat|lapdip|kneeroll|saddleroll|jawturn|orbitlift|sightline|downlook|browseat|lowpupil|lowregard|templerise|templegaze|glideiris|vaultiris|socketglide|socketvault|socketstill|glintseat|bankfront|dartfront|sidebend|sidepull|plumbarm|turnarm|deepreturn|freehang|kneeward|hipward|swingback|stayarm|lappleat|lapink|openloop|rollloop|shortloop|petalloop|rayturn|early|highpart|litpart|bothpart|vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil|lipweave|deepweave|bracearm|bracethumb|braceboth|palmrail|bracerail) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc roll/turnsilk roll/bluefold tips/notch tips/sweepcuff tips/elbow tips/cuffshade palm/slip palm/drapehand palm/foldshade palm/cufflip)
                case "$target" in
                    loft) later+=(knee/loft knee/kneepull) ;;
                    seatloft) later+=(knee/loft knee/kneelock knee/kneepull) ;;
                    threadseat|quiet|braid|wrap|quietwrap|zig|zigwrap|hipfork|coolbank|foldbank|leeward|backsweep|longarc|gust|cuffguide|gripfront|gripcurl|gripskin|templefold|templelight|earloop|earlift|browfan|browrose|browboth|twinaxis|twinnod|pairlevel|pairnod|pairmark|pairiris|pairroll|lidrise|lidtilt|lidcrest|lidarc|irisbank|irisvault|lidrest|lashfan|lashpair|lashdepth|freegrain|hiprest|hanggrain|hangrest|carryloop|hitchloop|bridgefold|bridgehitch|kneefan|hipfan|twinfan|fanfacing|fantip|fanboth|trainarch|trainroll|trainarc|turnseat|droppedcollar|windbank|dressed|tailwind|edgecurl|windcurl|forkink|pleatpull|pleatink|leeveil|windeye|leeeye|wavearc|wavebody|waveboth|quillarc|prismrise|prismarc|prismboth|prismturn|sidedark|sideglow|gripdent|gripedge|lipseat|lipline|lipboth|tipplane|tipink|tipboth|farpuff|pinroll|puffroll|outerpuff|outerroll|bluecrest|rosebank|crestbank|foamtip|tideline|foamtide|sprayroot|tideroot|kneerise|apronreach|thighturn|spreadseat|fanseat|lapdip|kneeroll|saddleroll|jawturn|orbitlift|sightline|downlook|browseat|lowpupil|lowregard|templerise|templegaze|glideiris|vaultiris|socketglide|socketvault|socketstill|glintseat|bankfront|dartfront|sidebend|sidepull|plumbarm|turnarm|deepreturn|freehang|kneeward|hipward|swingback|stayarm|lappleat|lapink|openloop|rollloop|shortloop|petalloop|rayturn|early|highpart|litpart|bothpart|vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil|lipweave|deepweave|bracearm|bracethumb|braceboth|palmrail|bracerail) later+=(knee/loft knee/kneelock knee/kneepull knee/threadseat)
                        case "$target" in
                            braid|wrap|quietwrap|zigwrap) later+=(returnlight/braid) ;;
                        esac
                        case "$target" in
                            wrap|quietwrap|zigwrap) later+=(returnlight/wrap) ;;
                        esac
                        case "$target" in
                            quiet|quietwrap) later+=(returnlight/quiet) ;;
                            zig|zigwrap) later+=(returnlight/zig) ;;
                            hipfork) later+=(train/fork) ;;
                            coolbank) later+=(train/bank) ;;
                            foldbank) later+=(train/fork train/bank) ;;
                            leeward|backsweep|longarc) later+=("lockdepth/$target") ;;
                            gust|cuffguide) later+=("sleevewind/$target") ;;
                            gripfront|gripcurl) later+=(sleevewind/cuffguide "grip/$target") ;;
                            gripskin) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin) ;;
                            templefold|templelight) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin "temple/$target") ;;
                            earloop|earlift) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight "temple/$target") ;;
                            browfan|browrose|browboth) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight "brow/$target") ;;
                            twinaxis|twinnod|pairlevel|pairnod|pairmark|pairiris) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight "brow/$target") ;;
                            pairroll) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll) ;;
                            lidrise|lidtilt|lidcrest) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll "lash/$target") ;;
                            lidarc) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc) ;;
                            irisbank|irisvault) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc "lash/$target") ;;
                            lidrest) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest) ;;
                            lashfan|lashpair) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest "lash/$target") ;;
                            lashdepth) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth) ;;
                            bracearm|bracethumb|braceboth|palmrail|bracerail) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth "gesture/$target") ;;
                            freegrain|hiprest|hanggrain|hangrest|carryloop|hitchloop|bridgefold|bridgehitch) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth "loop/$target") ;;
                            kneefan|hipfan|twinfan) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold "kneeroot/$target") ;;
                            fanfacing|fantip|fanboth) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan "kneeroot/$target") ;;
                            trainarch|trainroll|trainarc) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing "kneeroot/$target") ;;
                            turnseat) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc "kneeroot/$target") ;;
                            droppedcollar|windbank|dressed) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat "proportions/$target") ;;
                            tailwind|edgecurl|windcurl) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed "bowpath/$target") ;;
                            forkink|pleatpull|pleatink) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind "bowpath/$target") ;;
                            leeveil|windeye|leeeye) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind "hairbanks/$target") ;;
                            wavearc|wavebody|waveboth|quillarc) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye "wave/$target") ;;
                            prismrise|prismarc|prismboth) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc "prism/$target") ;;
                            prismturn) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth "prism/$target") ;;
                            sidedark) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc selvedge/edge) ;;
                            sideglow) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/edge) ;;
                            gripdent) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip) ;;
                            gripedge) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge) ;;
                            lipseat|lipline|lipboth) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge "rest/$target") ;;
                            tipplane|tipink|tipboth) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth "rest/$target") ;;
                            farpuff|pinroll|puffroll) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane "axis/$target") ;;
                            bluecrest|rosebank|crestbank) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll "forklight/$target") ;;
                            foamtip|tideline|foamtide|sprayroot|tideroot) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest "eddy/$target") ;;
                            kneerise|apronreach|thighturn) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline "thigh/$target") ;;
                            spreadseat) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/kneerise "thigh/$target") ;;
                            fanseat) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn "thigh/$target") ;;
                            lapdip|kneeroll|saddleroll) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat "saddle/$target") ;;
                            jawturn) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat saddle/saddleroll regard/jawturn) ;;
                            orbitlift|sightline|downlook|browseat|lowpupil|lowregard|templerise|templegaze) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat saddle/saddleroll regard/jawturn "regard/$target") ;;
                            glideiris|vaultiris|socketglide|socketvault|socketstill) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat saddle/saddleroll regard/jawturn regard/templerise "globe/$target") ;;
                            glintseat) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat saddle/saddleroll regard/jawturn regard/templerise globe/socketvault globe/glintseat) ;;
                            bankfront|dartfront|sidebend|sidepull|plumbarm|turnarm|deepreturn|freehang|kneeward|hipward|swingback|stayarm|lappleat|lapink|openloop|rollloop|shortloop|petalloop|rayturn|early|highpart|litpart|bothpart|vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat saddle/saddleroll regard/jawturn regard/templerise globe/socketvault globe/glintseat dart/bankfront)
                                case "$target" in
                                    dartfront) later+=(dart/dartfront) ;;
                                    sidebend) later+=(flank/sidebend) ;;
                                    sidepull) later+=(flank/sidebend flank/sidepull) ;;
                                    plumbarm) later+=(elbow/plumbarm) ;;
                                    turnarm) later+=(elbow/plumbarm elbow/turnarm) ;;
                                    deepreturn|freehang) later+=(elbow/plumbarm binding/"$target") ;;
                                    kneeward|hipward) later+=(balance/carry balance/"$target") ;;
                                    swingback) later+=(balance/carry balance/hipward balance/swingback) ;;
                                    stayarm) later+=(balance/carry balance/hipward balance/swingback balance/stayarm) ;;
                                    lappleat) later+=(pleat/lappleat) ;;
                                    lapink) later+=(pleat/lappleat pleat/lapink) ;;
                                    openloop) later+=(pleat/lappleat pleat/openloop) ;;
                                    rollloop) later+=(pleat/lappleat pleat/openloop pleat/rollloop) ;;
                                    shortloop|petalloop|rayturn|early|highpart|litpart|bothpart|vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil) later+=(pleat/lappleat pleat/openloop petal/shortloop)
                                        if [[ $target == petalloop ]]; then later+=(petal/petalloop); elif [[ $target == rayturn ]]; then later+=(ray/rayturn); elif [[ $target == early ]]; then later+=(release/early); fi
                                        case $target in highpart|bothpart|vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil) later+=(parting/highpart) ;; esac
                                        case $target in litpart|bothpart) later+=(parting/litpart) ;; esac
                                        case $target in vaultsweep|streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil) later+=(sweep/swept) ;; esac
                                        case $target in streamed|orbitsweep|browstack|longcoil|localcoil|softcoil|tuckcoil) later+=(sweep/streamed) ;; esac
                                        if [[ $target == orbitsweep ]]; then later+=(sweep/orbitsweep); fi
                                        case $target in browstack|longcoil|localcoil|softcoil|tuckcoil) later+=(sweep/browstack) ;; esac
                                        case $target in longcoil|localcoil|softcoil|tuckcoil) later+=(coil/longcoil) ;; esac
                                        case $target in localcoil|softcoil|tuckcoil) later+=(coil/localcoil) ;; esac
                                        case $target in softcoil|tuckcoil) later+=(coil/softcoil) ;; esac
                                        if [[ $target == tuckcoil ]]; then later+=(coil/tuckcoil); fi ;;
                                esac ;;
                            lipweave|deepweave) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/pinroll forklight/bluecrest eddy/tideline thigh/thighturn thigh/fanseat saddle/saddleroll "saddle/$target") ;;
                            outerpuff|outerroll) later+=(sleevewind/cuffguide grip/gripfront grip/gripskin temple/templelight brow/pairiris brow/pairroll lash/lidcrest lash/lidarc lash/irisvault lash/lidrest lash/lashpair lash/lashdepth loop/bridgefold kneeroot/twinfan kneeroot/fanfacing kneeroot/trainarc kneeroot/turnseat proportions/dressed bowpath/tailwind hairbanks/windeye wave/quillarc prism/prismboth prism/prismturn selvedge/grip selvedge/edge rest/lipboth rest/tipplane axis/outerpuff)
                                if [[ $target == outerroll ]]; then later+=(axis/pinroll); fi ;;
                        esac ;;
                    kneepin|kneepull|kneelock|kneespan) later+=("knee/$target") ;;
                    kneeseat) later+=(knee/kneepin knee/kneepull) ;;
                    frontaxis|laploop|hang) later+=("bearing/$target") ;;
                    bearing) later+=(bearing/frontaxis bearing/hang) ;;
                esac ;;
            lowroll) later+=(pitch/cleft ringlet/ringlet nape/nape nape/yoke wings/dropwing wings/sailor wings/boundwing roll/rollarc wings/lapel wings/anchored) ;;
        esac ;;
    inset|banks|wrapbelt|pool|glide|turnedge|rib|sternum|lean|swing|sash|hollow)
        stop=liningwidth
        later=("${both[@]}")
        for edit in "${folds[@]}"; do
            later+=("$edit")
            if [[ ${edit#*/} == "$target" ]]; then break; fi
        done ;;
    *) stop=$target ;;
esac
steps=(return/light knee/knee knee/bound axis/axis flank/flank fringe/swept
       fringe/brow skull/skull skull/day train/train curl/curl curl/hitch turnback/turnback turnback/mirror boundary/outline drape/drape fan/fan ink/ink ink/relief ink/nape current/current current/wash lining/lining lining/stream brim/seat brim/branch brim/release
       look/glance look/lower vault/vault vault/veil vault/tuck vault/flow quill/quill quill/slim grasp/grasp grasp/hook grasp/splay placket/facing loop/cup loop/gather loop/rose span/ease span/round span/releasearc span/seatarm span/matchrim span/kneerim sag/slack sag/shared sag/liningwidth)
last=fold
skirt_check=$skirt/proof.py
apply_study() {
    patch --batch --fuzz=0 -d "$out" -p1 < "$here/../2026-12-16-$1.patch"
}
for step in "${steps[@]}"; do
    if [[ $last == "$stop" ]]; then break; fi
    apply_study "$step"
    last=${step#*/}
    if [[ $last == turnback ]]; then skirt_check=$here/../2026-12-16-turnback/proof.py; fi
    if [[ $last == outline ]]; then cp "$here/../2026-12-16-boundary/boundary.py" "$out/$p/source/full/"; fi
    if [[ $last == knee ]]; then last=shin; fi
done
if [[ $last != "$stop" ]]; then echo "Unknown study $target" >&2; exit 2; fi
case "$target" in
    rest) apply_study axis/rest ;;
    shade) apply_study train/shade ;;
    prism) apply_study fan/prism ;;
    shadeonly) apply_study look/lower ;;
    slim) apply_study quill/slim ;;
esac
for edit in "${later[@]}"; do
    day=2026-12-24
    case $edit in globe/*|dart/*|flank/*|elbow/*|binding/*|balance/*|pleat/*|petal/*|ray/*|release/*|parting/*|sweep/*|coil/*) day=2026-12-25 ;; esac
    patch --batch --fuzz=0 -d "$out" -p1 < "$here/../$day-$edit.patch"
done
# Later studies provide their own pose-specific checks before rendering.
if [[ ${3:-} == --prepare-only ]]; then exit 0; fi
cd "$out"
export PYTHONDONTWRITEBYTECODE=1
for check in "$here/../2026-12-16-shoulder/contacts.py" "$here/../2026-12-16-gaze/containment.py" "$here/../2026-12-16-wind/proof.py" "$here/../2026-12-16-gesture/proof.py" "$here/proof.py" "$here/../2026-12-16-hand/proof.py" "$here/../2026-12-16-field/proof.py" "$here/../2026-12-16-throat/proof.py" "$hat/proof.py" "$tie/proof.py" "$skirt_check"; do
    PYTHONPATH="$out:$out/$p" "$py" "$check"
done
"$py" "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json" > build.log
sha256sum "$p/artwork.svg"
"$py" -m unittest discover -s "$p/tests" -t "$p"
